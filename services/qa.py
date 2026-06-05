from langchain_core.messages import HumanMessage
from core.llm import get_llm

llm = get_llm()

def ask_question(retriever, query):
    docs = retriever.invoke(query)

    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
Use the context if relevant.

Context:
{context}

Question: {query}
"""

    response = llm.invoke([HumanMessage(content=prompt)])

    return response.content