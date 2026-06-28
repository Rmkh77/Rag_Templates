from langchain_ollama import ChatOllama

from services.vector_store import load_vector_db


def ask_question(question):

    vectorstore = load_vector_db()

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 4}
    )

    docs = retriever.invoke(question)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    llm = ChatOllama(
        model="llama3.2",
        temperature=0
    )

    prompt = f"""
Use the provided context to answer the question.

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content