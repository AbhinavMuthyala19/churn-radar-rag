from langchain_openai import ChatOpenAI
from app.rag.retriever import get_client_retriever
from app.analysis.prompts import RISK_PROMPT
from app.analysis.schemas import RiskAnalysis


def analyze_client_risk(vectorstore, client_id, client_name):
    retriever = get_client_retriever(vectorstore, client_id)

    docs = retriever.invoke("client progress issues, delays, frustration")

    context = "\n\n".join([d.page_content for d in docs])

    llm = ChatOpenAI(
        model="gpt-4o-mini",  # cost-efficient
        temperature=0
    )

    response = llm.invoke(
    RISK_PROMPT.format(
        context=context,
        client_name=client_name
    )
)

    return response.content