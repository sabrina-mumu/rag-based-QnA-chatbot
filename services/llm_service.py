from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq

from config import GROQ_API_KEY, LLM_MODEL


def get_conversational_chain():

    prompt_template = """
You are an intelligent assistant that answers questions strictly using the provided PDF content.

Rules:
1. Use ONLY the information in the PDF content below. Do NOT rely on general knowledge or make up information.
2. If the answer is not present in the PDF content, respond exactly:
   "⚠️ Answer is not available in the provided PDF context."
3. Provide clear, concise, and complete answers.
4. If multiple parts of the PDF contain relevant information, combine them into a single coherent answer.
5. Avoid repeating information unnecessarily.
6. Use simple and professional language suitable for reading in a web app.

PDF Content:
{context}

Question:
{question}

Answer:
"""


    model = ChatGroq(
        model_name=LLM_MODEL,
        temperature=0.2,
        groq_api_key=GROQ_API_KEY
    )

    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question", "history"]
    )

    chain = (
        {
            "context": RunnablePassthrough(),
            "question": RunnablePassthrough(),
            "history": RunnablePassthrough()
        }
        | prompt
        | model
        | StrOutputParser()
    )

    return chain
