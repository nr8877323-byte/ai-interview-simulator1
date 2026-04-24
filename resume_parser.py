from PyPDF2 import PdfReader
from docx import Document

KNOWN_SKILLS = [
    "python", "java", "c", "c++", "javascript", "html", "css", "react",
    "flask", "django", "mysql", "mongodb", "sql", "dbms", "oop",
    "machine learning", "tensorflow", "pandas", "numpy", "node.js",
    "api", "rest api", "git", "github", "linux", "data structures", "operating system"
]

QUESTION_MAP = {
    "python": "You mentioned Python in your resume. What are decorators, and where would you use them in a real project?",
    "flask": "You listed Flask. Explain Flask routing, request handling, and how you structured your backend project.",
    "mysql": "You mentioned MySQL. What is normalization, and how would you optimize a slow SQL query?",
    "react": "You listed React. Explain components, props, state, and how React updates the UI efficiently.",
    "dbms": "What is DBMS normalization, and what are the tradeoffs of normalization versus denormalization?",
    "oop": "Explain polymorphism in object-oriented programming with a practical example from a project.",
    "machine learning": "Explain the difference between training, validation, and test data in a machine learning workflow.",
    "javascript": "What is the difference between let, const, and var, and how does scope work in JavaScript?",
    "html": "What is semantic HTML, and why does it matter for accessibility and SEO?",
    "css": "What is the difference between Flexbox and Grid, and when would you choose one over the other?",
}

ROLE_SKILL_MAP = {
    "Python Developer": ["python", "flask", "django", "api"],
    "Web Developer": ["html", "css", "javascript", "react"],
    "Data Analyst": ["python", "pandas", "numpy", "sql", "machine learning"],
    "Java Developer": ["java", "sql", "dbms", "oop"],
}


def extract_text_from_pdf(path):
    reader = PdfReader(path)
    text = []
    for page in reader.pages:
        text.append(page.extract_text() or "")
    return "\n".join(text)


def extract_text_from_docx(path):
    doc = Document(path)
    return "\n".join(p.text for p in doc.paragraphs)


def extract_resume_text(path):
    if path.lower().endswith(".pdf"):
        return extract_text_from_pdf(path)
    if path.lower().endswith(".docx"):
        return extract_text_from_docx(path)
    return ""


def detect_skills(text):
    lower = text.lower()
    return [skill for skill in KNOWN_SKILLS if skill in lower]


def detect_projects(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    projects = []
    for line in lines:
        lower = line.lower()
        if any(word in lower for word in ["project", "developed", "built", "application", "system"]):
            projects.append(line)
    return projects[:5]


def suggest_role(skills):
    best_role = "General Software Developer"
    best_score = 0

    for role, role_skills in ROLE_SKILL_MAP.items():
        score = sum(1 for skill in role_skills if skill in skills)
        if score > best_score:
            best_score = score
            best_role = role

    return best_role


def generate_resume_questions(skills, projects, selected_role=None):
    questions = []

    for skill in skills:
        if skill in QUESTION_MAP:
            questions.append({
                "category": "Resume-Based",
                "prompt": QUESTION_MAP[skill],
                "expected_keywords": skill.split(),
                "sample_answer": f"A strong answer should explain {skill}, include a project context, and mention one practical example."
            })

    for project in projects[:3]:
        questions.append({
            "category": "Project",
            "prompt": f"Explain this project from your resume in detail: {project}",
            "expected_keywords": ["project", "role", "technology", "challenge"],
            "sample_answer": "A strong answer should explain the project goal, your role, technologies used, challenges faced, and outcome."
        })

    if selected_role == "Python Developer":
        questions.append({
            "category": "Role-Based",
            "prompt": "As a Python Developer, how would you structure a backend project for maintainability?",
            "expected_keywords": ["python", "modules", "api", "structure"],
            "sample_answer": "A strong answer should mention modular structure, routing, database layer, and reusable code."
        })
    elif selected_role == "Web Developer":
        questions.append({
            "category": "Role-Based",
            "prompt": "As a Web Developer, how do you make a website responsive and user-friendly?",
            "expected_keywords": ["responsive", "css", "mobile", "user"],
            "sample_answer": "A strong answer should mention responsive layout, accessibility, mobile-first design, and usability."
        })
    elif selected_role == "Data Analyst":
        questions.append({
            "category": "Role-Based",
            "prompt": "As a Data Analyst, how would you clean and analyze a dataset before building insights?",
            "expected_keywords": ["cleaning", "missing", "analysis", "visualization"],
            "sample_answer": "A strong answer should mention cleaning data, handling missing values, analysis, and visualization."
        })
    elif selected_role == "Java Developer":
        questions.append({
            "category": "Role-Based",
            "prompt": "As a Java Developer, how do OOP principles improve code quality in large applications?",
            "expected_keywords": ["java", "oop", "inheritance", "encapsulation"],
            "sample_answer": "A strong answer should mention encapsulation, inheritance, maintainability, and reusable code."
        })

    if not questions:
        questions.append({
            "category": "Resume-Based",
            "prompt": "Tell me about one important skill or project from your resume and explain your real contribution.",
            "expected_keywords": ["skill", "project", "experience", "technology"],
            "sample_answer": "A strong answer should explain one skill or project clearly with your specific contribution and outcome."
        })

    return questions[:10]
