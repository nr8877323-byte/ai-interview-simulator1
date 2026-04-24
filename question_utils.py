import random
from question_bank import QUESTION_BANK


def get_random_questions(category, difficulty="medium", count=3):
    if category not in QUESTION_BANK:
        return []

    bucket = QUESTION_BANK[category].get(difficulty, [])
    if len(bucket) <= count:
        return bucket

    return random.sample(bucket, count)


def get_mixed_questions(difficulty="medium"):
    categories = ["hr", "dbms", "oop", "os", "cn", "dsa", "projects", "behavioral"]
    questions = []

    for category in categories:
        questions.extend(get_random_questions(category, difficulty, 1))

    return questions


def apply_company_mode(questions, company_mode):
    if company_mode == "tcs":
        return sorted(
            questions,
            key=lambda q: 0 if q["category"] in ["HR", "Behavioral"] else 1
        )

    if company_mode == "infosys":
        return sorted(
            questions,
            key=lambda q: 0 if q["category"] in ["HR", "DBMS", "OOP"] else 1
        )

    if company_mode == "startup":
        return sorted(
            questions,
            key=lambda q: 0 if q["category"] in ["Project", "Technical", "Resume-Based"] else 1
        )

    if company_mode == "product":
        return sorted(
            questions,
            key=lambda q: 0 if q["category"] in ["DSA", "Technical", "OOP"] else 1
        )

    return questions
