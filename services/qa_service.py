import time
from services.vector_service import load_vector_store
from services.llm_service import get_conversational_chain
from utils.helpers import distance_to_percent
from groq import APIStatusError

MAX_L2_DISTANCE = 2.0  # L2 distance for embeddings

def safe_groq_call(chain, context, question):
    """Call Groq LLM safely with retry"""
    try:
        return chain.invoke({
            "context": context,
            "question": question
        })
    except APIStatusError:
        time.sleep(20)
        return "⚠️ Answer is not available in the provided PDF context."


def run_query(user_question, similarity_percent=50):
    """
    Run user query strictly using PDF context only.
    similarity_percent: 0–100 slider, higher = more lenient
    """
    db = load_vector_store()
    results = db.similarity_search_with_score(user_question, k=5)

    distance_threshold = MAX_L2_DISTANCE * (1 - similarity_percent / 100)
    filtered_results = [(doc, score) for doc, score in results if score <= distance_threshold]

    if not filtered_results:
        return "⚠️ Answer is not available in the provided PDF context."

    context_text = "\n\n".join([doc.page_content for doc, _ in filtered_results])

    if not context_text.strip():
        return "⚠️ Answer is not available in the provided PDF context."

    chain = get_conversational_chain()
    answer = safe_groq_call(chain, context_text, user_question)

    if not answer.strip() or "not available in the provided pdf context" in answer.lower():
        answer = "⚠️ Answer is not available in the provided PDF context."

    return answer
