import os
import requests
import streamlit as st

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

st.set_page_config(page_title="Credit Research Assistant", layout="wide")

st.title("Credit Research Assistant")
st.write("Upload a financial document and ask credit-risk questions with evidence-backed answers.")


uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file is not None:
    if st.button("Index document"):
        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                "application/pdf"
            )
        }
        response = requests.post(
            f"{API_BASE_URL}/documents/upload",
            files=files,
            timeout=120
        )

        if response.ok:
            result = response.json()
            st.session_state["document_id"] = result["document_id"]
            st.success(f"Indexed {result['chunks_created']} chunks.")
            st.json(result)
        else:
            st.error(response.text)

st.divider()

question = st.text_input("Ask a question")

if st.button("Ask"):
    document_id = st.session_state.get("document_id")

    if not document_id:
        st.warning("Upload and index a document first.")
    else:
        payload = {
            "question": question,
            "document_id": document_id
        }

        response = requests.post(
            f"{API_BASE_URL}/ask",
            json=payload,
            timeout=120
        )

        if response.ok:
            result = response.json()

            st.subheader("Answer")
            st.write(result["answer"])

            st.subheader("Key Risks")
            for risk in result["key_risks"]:
                st.write(f"- {risk}")

            st.subheader("Evidence")
            for item in result["evidence"]:
                st.write(
                    f"**Claim:** {item['claim']}  \n"
                    f"**Source:** {item['source']}, page {item['page']}"
                )

            st.subheader("Validation")
            st.write(f"Confidence: **{result['confidence']}**")
            st.write(f"Needs human review: **{result['needs_human_review']}**")

            if result["validation_warnings"]:
                st.warning(result["validation_warnings"])
        else:
            st.error(response.text)