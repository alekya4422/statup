from openai import OpenAI

from src.config import OPENAI_API_KEY
from src.database import query_historic_facts
from src.search import get_live_news_context


def compile_quiz_data(sport, difficulty):
    from src.database import setup_and_populate_db

    setup_and_populate_db()
    db_query = f"{sport} history cup championships rules records"
    db_matches = query_historic_facts(sport=sport, query_text=db_query, n_results=2)
    db_context = "\n".join(db_matches) if db_matches else "No offline historic data recorded."

    web_context = get_live_news_context(sport)
    unified_context = f"=== HISTORICAL FACTS ===\n{db_context}\n\n=== LIVE INTERNET NEWS ===\n{web_context}"

    if not OPENAI_API_KEY:
        return build_local_template_quiz(sport, difficulty, unified_context), unified_context

    client = OpenAI(api_key=OPENAI_API_KEY)
    system_instruction = (
        "You are an expert sports quiz creator. Write multiple-choice questions using only the context below."
        "Do not hallucinate. Keep explanations grounded in the provided context.\n\n"
        f"CONTEXT DETAILS:\n{unified_context}"
    )
    user_prompt = (
        f"Generate exactly 3 unique multiple-choice questions for the sport: {sport}.\n"
        f"Difficulty target: {difficulty}.\n\n"
        "Format each question exactly as follows:\n"
        "Question: [Question text here]\n"
        "A) [Option A]\n"
        "B) [Option B]\n"
        "C) [Option C]\n"
        "D) [Option D]\n"
        "Correct Answer: [Single Letter, e.g., A]\n"
        "Explanation: [Detailed background reasoning grounded in the context]\n"
        "---"
    )

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.7,
    )
    return response.choices[0].message.content, unified_context


def build_local_template_quiz(sport, difficulty, context):
    if sport == "Football":
        question = "Which country hosted and won the first FIFA World Cup?"
        options = ["Uruguay", "Brazil", "Argentina", "Germany"]
        answer = "A"
        explanation = "The context states that Uruguay hosted and won the inaugural FIFA World Cup in 1930."
    elif sport == "Cricket":
        question = "Where was the first official Test match between Australia and England played?"
        options = ["Lord's", "Melbourne Cricket Ground", "Wankhede Stadium", "Eden Gardens"]
        answer = "B"
        explanation = "The historical fact says the first official Test match took place at the Melbourne Cricket Ground."
    elif sport == "Badminton":
        question = "Which country won the Thomas Cup in 2022?"
        options = ["Indonesia", "India", "China", "Denmark"]
        answer = "B"
        explanation = "India defeated Indonesia 3-0 to win its first Thomas Cup title in 2022."
    else:
        question = f"What is one notable fact about {sport}?"
        options = ["It has a rich history", "It has no tournaments", "It is not popular", "It was invented in 2000"]
        answer = "A"
        explanation = "This is a fallback question generated from the available sports context."

    quiz_lines = [
        f"Question: {question}",
        f"A) {options[0]}",
        f"B) {options[1]}",
        f"C) {options[2]}",
        f"D) {options[3]}",
        f"Correct Answer: {answer}",
        f"Explanation: {explanation}",
        "---",
        f"Difficulty: {difficulty}",
        f"Context Summary: {context[:220]}",
    ]
    return "\n".join(quiz_lines)
