from dataclasses import dataclass
from functools import wraps
from pathlib import Path
from typing import List

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename

from ai_interviewer import generate_follow_up
from database import (
    create_user,
    get_history_by_user,
    get_latest_resume,
    get_user_by_email,
    init_db,
    save_interview_record,
    save_resume,
)
from question_utils import apply_company_mode, get_mixed_questions, get_random_questions
from resume_parser import (
    detect_projects,
    detect_skills,
    extract_resume_text,
    generate_resume_questions,
    suggest_role,
)

from database import (
    create_user,
    get_average_score,
    get_history_by_user,
    get_latest_resume,
    get_recent_interviews,
    get_total_interviews,
    get_total_resumes,
    get_total_users,
    get_user_by_email,
    init_db,
    save_interview_record,
    save_resume,
)


app = Flask(__name__)
ADMIN_EMAIL = "admin@gmail.com"
app.secret_key = "final-year-project-demo"
app.config["UPLOAD_FOLDER"] = str(Path(__file__).with_name("uploads"))
init_db()


@dataclass(frozen=True)
class Question:
    category: str
    prompt: str
    expected_keywords: List[str]
    sample_answer: str


def login_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please login first.")
            return redirect(url_for("login"))
        return view_func(*args, **kwargs)
    return wrapper


def reset_interview():
    session["current_index"] = 0
    session["results"] = []
    session["history_saved"] = False
    session["follow_up_question"] = None
    session["last_main_question"] = None
    session["spoken_feedback"] = ""


def evaluate_answer(answer, question):
    normalized = answer.lower().strip()
    matched = [k for k in question.expected_keywords if k.lower() in normalized]
    keyword_score = min(len(matched), 4)
    word_count = len(answer.split())
    length_score = 2 if word_count >= 10 else 1 if word_count >= 5 else 0
    relevance_score = 3 if matched else 1 if normalized else 0
    total = min(keyword_score + length_score + relevance_score, 10)
    missing = [k for k in question.expected_keywords if k not in matched]

    if not normalized:
        suggestion = "Answer in 2 to 4 clear sentences."
    elif total >= 8:
        suggestion = "Strong answer. Add one practical example."
    elif total >= 5:
        suggestion = "Good answer, but add more key terms and detail."
    else:
        suggestion = "Start with a clear definition and explain with an example."

    return {
        "score": total,
        "matched_keywords": matched,
        "missing_keywords": missing,
        "suggestion": suggestion,
    }


def convert_dicts_to_questions(items):
    return [Question(**item) for item in items]


def load_questions(interview_type):
    if interview_type == "resume":
        return convert_dicts_to_questions(session.get("resume_questions", []))
    if interview_type == "mixed":
        return convert_dicts_to_questions(session.get("mixed_questions", []))
    if interview_type == "hr":
        return convert_dicts_to_questions(session.get("hr_questions", []))
    if interview_type == "technical":
        return convert_dicts_to_questions(session.get("technical_questions", []))
    return []


def build_improvement_roadmap(summary, results_data):
    weakest_area = min(summary, key=summary.get)

    weak_questions = [
        item["question"] for item in results_data if item["score"] <= 5
    ][:3]

    roadmap = {
        "weakest_area": weakest_area,
        "focus_topics": weak_questions if weak_questions else ["Revise core concepts and practice structured answers."],
        "tips": [
            "Answer in 2 to 4 clear sentences.",
            "Use key technical terms from the question.",
            "Add one project-based example when possible.",
            "Practice weak topics before the next interview.",
        ],
    }
    return roadmap


def get_spoken_feedback(score, style="friendly"):
    if style == "strict":
        if score <= 4:
            return "Your answer is weak. Be more specific and technically clear."
        if score <= 7:
            return "Average answer. You need more depth and stronger examples."
        return "Good answer. Now be ready for a deeper follow-up."

    if style == "formal":
        if score <= 4:
            return "Your response is not sufficiently detailed. Please explain more clearly."
        if score <= 7:
            return "Your response is acceptable, but it would benefit from stronger technical detail."
        return "That is a strong response. Let us proceed to the next question."

    if score <= 4:
        return "Good try. Please explain a little more clearly and add an example."
    if score <= 7:
        return "Nice start. Add a bit more technical detail to strengthen your answer."
    return "Well done. That was a strong answer. Let us move to the next one."


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]

        if get_user_by_email(email):
            flash("Email already registered.")
            return render_template("register.html")

        create_user(name, email, generate_password_hash(password))
        flash("Registration successful. Please login.")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        password = request.form["password"]

        user = get_user_by_email(email)

        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["user_email"] = user["email"]
            return redirect(url_for("home"))

        flash("Invalid email or password.")

    return render_template("login.html")




@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/")
@login_required
def home():
    resume = get_latest_resume(session["user_id"])
    return render_template("index.html", user_name=session["user_name"], resume=resume)


@app.route("/upload-resume", methods=["GET", "POST"])
@login_required
def upload_resume():
    upload_path = Path(app.config["UPLOAD_FOLDER"])
    if upload_path.exists() and not upload_path.is_dir():
        flash("The uploads path is a file. Delete it and create an uploads folder.")
        return redirect(url_for("home"))
    upload_path.mkdir(parents=True, exist_ok=True)

    if request.method == "POST":
        file = request.files.get("resume")
        if not file or file.filename == "":
            flash("Please choose a resume file.")
            return render_template("upload_resume.html", user_name=session["user_name"])

        filename = secure_filename(file.filename)
        path = upload_path / filename
        file.save(path)

        text = extract_resume_text(str(path))
        skills = detect_skills(text)
        projects = detect_projects(text)
        suggested_role = suggest_role(skills)

        save_resume(session["user_id"], filename, text, skills, projects, suggested_role)

        session["resume_skills"] = skills
        session["resume_projects"] = projects
        session["suggested_role"] = suggested_role

        flash("Resume uploaded and analyzed successfully.")
        return redirect(url_for("resume_analysis"))

    return render_template("upload_resume.html", user_name=session["user_name"])


@app.route("/resume-analysis", methods=["GET", "POST"])
@login_required
def resume_analysis():
    skills = session.get("resume_skills", [])
    projects = session.get("resume_projects", [])
    suggested_role = session.get("suggested_role", "General Software Developer")

    if request.method == "POST":
        selected_role = request.form.get("selected_role", suggested_role)
        session["selected_role"] = selected_role
        session["resume_questions"] = generate_resume_questions(skills, projects, selected_role)
        flash("Role selected. You can now start your resume-based interview.")
        return redirect(url_for("home"))

    return render_template(
        "resume_analysis.html",
        user_name=session["user_name"],
        skills=skills,
        projects=projects,
        suggested_role=suggested_role,
    )


@app.route("/start", methods=["POST"])
@login_required
def start_interview():
    interview_type = request.form.get("interview_type", "mixed")
    difficulty = request.form.get("difficulty", "medium")
    company_mode = request.form.get("company_mode", "general")
    interviewer_style = request.form.get("interviewer_style", "friendly")

    session["difficulty"] = difficulty
    session["company_mode"] = company_mode
    session["interviewer_style"] = interviewer_style

    if interview_type == "resume":
        if not session.get("resume_questions"):
            flash("Please upload a resume and select a role first.")
            return redirect(url_for("upload_resume"))
        session["resume_questions"] = apply_company_mode(
            session.get("resume_questions", []),
            company_mode,
        )

    elif interview_type == "mixed":
        mixed_questions = get_mixed_questions(difficulty)
        session["mixed_questions"] = apply_company_mode(mixed_questions, company_mode)

    elif interview_type == "hr":
        hr_questions = get_random_questions("hr", difficulty, 5)
        session["hr_questions"] = apply_company_mode(hr_questions, company_mode)

    elif interview_type == "technical":
        technical_questions = []
        technical_questions.extend(get_random_questions("dbms", difficulty, 1))
        technical_questions.extend(get_random_questions("oop", difficulty, 1))
        technical_questions.extend(get_random_questions("os", difficulty, 1))
        technical_questions.extend(get_random_questions("cn", difficulty, 1))
        technical_questions.extend(get_random_questions("dsa", difficulty, 1))
        session["technical_questions"] = apply_company_mode(technical_questions, company_mode)

    session["interview_type"] = interview_type
    reset_interview()
    return redirect(url_for("interview"))


@app.route("/interview", methods=["GET", "POST"])
@login_required
def interview():
    interview_type = session.get("interview_type")
    if not interview_type:
        return redirect(url_for("home"))

    questions = load_questions(interview_type)
    current_index = session.get("current_index", 0)
    follow_up_question = session.get("follow_up_question")
    last_main_question = session.get("last_main_question")

    if request.method == "POST":
        answer = request.form.get("answer", "").strip()

        if follow_up_question and last_main_question:
            evaluation = evaluate_answer(answer, Question(
                category=last_main_question["category"],
                prompt=follow_up_question,
                expected_keywords=last_main_question["expected_keywords"],
                sample_answer="A strong follow-up answer should be clear, specific, and practical."
            ))

            session["spoken_feedback"] = get_spoken_feedback(
                evaluation["score"],
                session.get("interviewer_style", "friendly"),
            )

            results = session.get("results", [])
            results.append({
                "question": follow_up_question,
                "category": f'{last_main_question["category"]} Follow-Up',
                "answer": answer,
                "sample_answer": "A strong follow-up answer should be clear, specific, and practical.",
                **evaluation,
            })
            session["results"] = results
            session["follow_up_question"] = None
            session["last_main_question"] = None
            session["current_index"] = current_index + 1

            if session["current_index"] >= len(questions):
                return redirect(url_for("results"))

            return redirect(url_for("interview"))

        question = questions[current_index]
        evaluation = evaluate_answer(answer, question)

        session["spoken_feedback"] = get_spoken_feedback(
            evaluation["score"],
            session.get("interviewer_style", "friendly"),
        )

        results = session.get("results", [])
        results.append({
            "question": question.prompt,
            "category": question.category,
            "answer": answer,
            "sample_answer": question.sample_answer,
            **evaluation,
        })
        session["results"] = results

        follow_up = generate_follow_up(
            question.prompt,
            answer,
            evaluation["score"],
            question.category,
        )

        session["follow_up_question"] = follow_up
        session["last_main_question"] = {
            "category": question.category,
            "expected_keywords": question.expected_keywords,
        }

        return redirect(url_for("interview"))

    if current_index >= len(questions):
        return redirect(url_for("results"))

    progress = f"{current_index + 1} / {len(questions)}"
    progress_percent = int(((current_index + 1) / len(questions)) * 100)

    if follow_up_question:
        return render_template(
            "interview.html",
            question_text=follow_up_question,
            question_category="AI Follow-Up",
            progress=progress,
            progress_percent=progress_percent,
            interview_type=interview_type.title(),
            user_name=session["user_name"],
            interviewer_style=session.get("interviewer_style", "friendly"),
            spoken_feedback=session.get("spoken_feedback", ""),
        )

    question = questions[current_index]
    return render_template(
        "interview.html",
        question_text=question.prompt,
        question_category=question.category,
        progress=progress,
        progress_percent=progress_percent,
        interview_type=interview_type.title(),
        user_name=session["user_name"],
        interviewer_style=session.get("interviewer_style", "friendly"),
        spoken_feedback=session.get("spoken_feedback", ""),
    )


@app.route("/results")
@login_required
def results():
    results_data = session.get("results", [])
    if not results_data:
        return redirect(url_for("home"))

    total_score = sum(item["score"] for item in results_data)
    max_score = len(results_data) * 10
    average_score = round(total_score / len(results_data), 1)

    category_scores = {}
    for item in results_data:
        category_scores.setdefault(item["category"], []).append(item["score"])

    summary = {category: round(sum(scores) / len(scores), 1) for category, scores in category_scores.items()}
    strongest_area = max(summary, key=summary.get)
    weakest_area = min(summary, key=summary.get)
    roadmap = build_improvement_roadmap(summary, results_data)

    if not session.get("history_saved"):
        save_interview_record(
            session["user_id"],
            session.get("interview_type", "mixed").title(),
            total_score,
            average_score,
            strongest_area,
            weakest_area,
        )
        session["history_saved"] = True

    return render_template(
        "results.html",
        results=results_data,
        total_score=total_score,
        max_score=max_score,
        average_score=average_score,
        summary=summary,
        strongest_area=strongest_area,
        weakest_area=weakest_area,
        roadmap=roadmap,
        user_name=session["user_name"],
    )


@app.route("/history")
@login_required
def history():
    records = get_history_by_user(session["user_id"])
    return render_template("history.html", records=records, user_name=session["user_name"])

@app.route("/admin")
@login_required
def admin_dashboard():
    if session.get("user_email") != ADMIN_EMAIL:
        flash("You are not allowed to access the admin dashboard.")
        return redirect(url_for("home"))

    stats = {
        "total_users": get_total_users(),
        "total_resumes": get_total_resumes(),
        "total_interviews": get_total_interviews(),
        "average_score": get_average_score(),
    }

    recent_interviews = get_recent_interviews()

    return render_template(
        "admin.html",
        user_name=session["user_name"],
        stats=stats,
        recent_interviews=recent_interviews,
    )




if __name__ == "__main__":
    app.run(debug=True)
