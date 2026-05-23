from app.config import *

from app.rag.vectorstore import load_vector_store
from app.chat.chat_engine import chat_with_client
from app.analysis.risk_engine import analyze_client_risk


def run_test():
    vs = load_vector_store()

    client_id = "karthik_kumar_kandakumar"
    client_name = "Karthik Kumar Kandakumar"

    # Generate risk once
    risk_output = analyze_client_risk(vs, client_id, client_name)

    history = []

    q1 = "Why is this client medium risk?"
    r1 = chat_with_client(vs, client_id, q1, history, risk_output)
    print("\nQ1:", q1)
    print("A1:", r1)

    history.append({"role": "user", "content": q1})
    history.append({"role": "assistant", "content": r1})

    q2 = "What are his strongest achievements?"
    r2 = chat_with_client(vs, client_id, q2, history, risk_output)
    print("\nQ2:", q2)
    print("A2:", r2)


if __name__ == "__main__":
    run_test()