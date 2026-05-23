from langchain_openai import ChatOpenAI
from app.rag.retriever import get_client_retriever
from app.chat.chat_prompts import CHAT_PROMPT


def format_history(chat_history):
    if not chat_history:
        return "No prior conversation."

    formatted = []
    for msg in chat_history[-5:]:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        formatted.append(f"{role.upper()}: {content}")

    return "\n".join(formatted)


def format_risk_context(risk_summary):
    if not risk_summary:
        return "No risk analysis available."

    return f"""
Client Risk Summary:
{risk_summary}
"""


def chat_with_client(vectorstore, client_id, question, chat_history=None, risk_summary=None):
    retriever = get_client_retriever(vectorstore, client_id, mode="chat")

    docs = retriever.invoke(question)

    context = "\n\n".join([d.page_content for d in docs])

    history_text = format_history(chat_history)
    risk_text = format_risk_context(risk_summary)

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    response = llm.invoke(
        CHAT_PROMPT.format(
            history=history_text,
            context=context,
            question=question,
            risk_context=risk_text
        )
    )

    return response.content