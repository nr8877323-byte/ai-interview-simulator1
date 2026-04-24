def get_answer_level(score):
    if score <= 4:
        return "weak"
    if score <= 7:
        return "medium"
    return "strong"


def keyword_follow_up(answer_text):
    answer = answer_text.lower()

    if "flask" in answer:
        return "You mentioned Flask. How did you handle routing, templates, or database integration in that project?"

    if "django" in answer:
        return "You mentioned Django. How is Django different from Flask, and why would you choose it?"

    if "mysql" in answer or "sql" in answer:
        return "You mentioned MySQL or SQL. How did you design your tables, and did you use normalization?"

    if "react" in answer:
        return "You mentioned React. How did you manage state and component communication in your project?"

    if "api" in answer:
        return "You mentioned an API. Can you explain the request-response flow and how you tested it?"

    if "python" in answer:
        return "You mentioned Python. Which Python features or libraries were most useful in your project?"

    if "project" in answer:
        return "Can you explain your exact role in that project and one technical challenge you solved?"

    if "machine learning" in answer or "model" in answer:
        return "You mentioned machine learning. How did you train, test, and evaluate your model?"

    if "html" in answer or "css" in answer or "javascript" in answer:
        return "You mentioned frontend technologies. How did you make the interface responsive and user-friendly?"

    return None


def generate_follow_up(question_text, answer_text, score, category):
    keyword_question = keyword_follow_up(answer_text)
    if keyword_question:
        return keyword_question

    level = get_answer_level(score)

    if category == "HR":
        if level == "weak":
            return "Can you explain that with a real example from your college or project experience?"
        if level == "medium":
            return "That is a good start. What specific strength helped you most in team work?"
        return "Good answer. Now tell me how that strength would help you in a real company environment."

    if category in ["Technical", "DBMS", "OOP", "OS", "CN", "DSA"]:
        if level == "weak":
            return "Can you first explain the basic definition in simpler words?"
        if level == "medium":
            return "Can you give one practical example or real use case for that concept?"
        return "Good. Now go one level deeper and explain where this concept is used in real systems or projects."

    if category in ["Project", "Resume-Based", "Role-Based"]:
        if level == "weak":
            return "What exactly was your role in that project?"
        if level == "medium":
            return "What technical challenge did you face in that project, and how did you solve it?"
        return "If you had to scale that project for many users, what would you improve?"

    if level == "weak":
        return "Can you explain your answer in a clearer and more detailed way?"
    if level == "medium":
        return "Can you support your answer with one example?"
    return "Good answer. Now can you explain the advanced side of it?"
