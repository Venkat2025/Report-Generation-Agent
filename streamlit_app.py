import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="AI Report Generator",
    layout="wide"
)

st.title("📊 AI Report Generation System")

st.write(
"""
Ask questions about the banking database and generate automated analysis reports.
"""
)

# Query history
if "history" not in st.session_state:
    st.session_state.history = []

# Question input
question = st.text_input(
    "Enter your question",
    placeholder="Example: Show top 5 customers with highest account balance"
)

if st.button("Generate Report"):

    if question.strip() == "":
        st.warning("Please enter a question")
    else:

        with st.spinner("Running multi-agent analysis..."):

            try:

                response = requests.post(
                    f"{API_URL}/ask",
                    json={"question": question}
                )

                data = response.json()

                if data["status"] == "success":

                    st.success("Report generated successfully")

                    st.session_state.history.append(question)

                    # Summary
                    st.subheader("Executive Summary")
                    st.write(data["summary"])

                    # Results count
                    st.subheader("Query Results Count")
                    st.write(data["query_results_count"])

                    # Download PDF
                    if data["pdf_path"]:

                        pdf_url = f"{API_URL}/download/{data['pdf_path']}"

                        st.subheader("Download Report")

                        st.markdown(
                            f"[Download PDF Report]({pdf_url})"
                        )

                else:
                    st.error(data["error"])

            except Exception as e:
                st.error(str(e))


# Sidebar history
st.sidebar.title("Query History")

for q in st.session_state.history[::-1]:
    st.sidebar.write(q)