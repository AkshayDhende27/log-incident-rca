import streamlit as st
from openai import OpenAI

st.title("AI Log & Incident Analyzer")
st.write("Paste a Kubernetes, Terraform, or application error log below.")

api_key = st.sidebar.text_input("OpenRouter API Key", type="password")
model = st.sidebar.selectbox(
    "Model",
    [
        "openrouter/free",
        "openai/gpt-4o-mini",
        "anthropic/claude-3.5-sonnet",
        "google/gemini-2.5-flash",
    ],
)

log_input = st.text_area("Error Log", height=200, placeholder="CrashLoopBackOff...")

if st.button("Analyze Log"):
    if not api_key or not log_input.strip():
        st.warning("Please enter both your OpenRouter API key and a log snippet.")
    else:
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )
        with st.spinner("Analyzing..."):
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are a senior SRE. Analyze the provided error log. "
                            "Return: 1) Likely Root Cause, 2) Exact Fix/Command, "
                            "and 3) Severity (Low/Medium/High)."
                        ),
                    },
                    {"role": "user", "content": log_input},
                ],
            )
            st.markdown(response.choices[0].message.content)
