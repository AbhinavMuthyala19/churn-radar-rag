from app.config import *

from app.rag.vectorstore import load_vector_store
from app.analysis.risk_engine import analyze_client_risk


def run_test():
    vs = load_vector_store()

    result = analyze_client_risk(
        vs,
        client_id="karthik_kumar_kandakumar",
        client_name="Karthik Kumar Kandakumar"
    )

    print("\n=== RISK ANALYSIS ===\n")
    print(result)


if __name__ == "__main__":
    run_test()