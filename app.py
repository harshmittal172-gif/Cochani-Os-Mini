"""
Cochani OS Mini — AI Operations Assistant
------------------------------------------
Upload messy sales / inventory data (CSV) and get instant,
LLM-generated operational insights on a live dashboard.

Built by Divyansh Mittal — an operator who builds the tools.

Run locally:
    pip install -r requirements.txt
    streamlit run app.py
Then open http://localhost:8501
"""

import os
import pandas as pd
import streamlit as st
import anthropic   # swap for `openai` if you prefer

# ---------------------------------------------------------------------------
# CONFIG
# ---------------------------------------------------------------------------
st.set_page_config(page_title="Cochani OS Mini", page_icon="📊", layout="wide")

# API key is read from an environment variable — NEVER hard-code keys.
#   export ANTHROPIC_API_KEY="your-key-here"
API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")


# ---------------------------------------------------------------------------
# LLM CALL
# ---------------------------------------------------------------------------
def get_ai_insights(data_summary: str) -> str:
    """Send a data summary to the LLM and return operational insights."""
    if not API_KEY:
        return ("⚠️  No API key found. Set ANTHROPIC_API_KEY to enable AI insights. "
                "The dashboard below still works without it.")

    client = anthropic.Anthropic(api_key=API_KEY)
    prompt = (
        "You are an operations analyst. Given this summary of a retail "
        "sales/inventory dataset, give 3 concise, actionable insights a "
        "store manager could act on this week. Be specific and commercial.\n\n"
        f"{data_summary}"
    )
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text


# ---------------------------------------------------------------------------
# DATA PROCESSING
# ---------------------------------------------------------------------------
def summarise(df: pd.DataFrame) -> str:
    """Build a compact text summary of the dataframe for the LLM."""
    lines = [
        f"Rows: {len(df)}",
        f"Columns: {', '.join(df.columns)}",
    ]
    numeric = df.select_dtypes("number")
    for col in numeric.columns:
        lines.append(f"{col}: total={numeric[col].sum():.0f}, "
                     f"avg={numeric[col].mean():.1f}")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# UI
# ---------------------------------------------------------------------------
st.title("📊 Cochani OS Mini")
st.caption("AI Operations Assistant — turn messy data into decisions.")

uploaded = st.file_uploader("Upload your sales / inventory CSV", type="csv")

if uploaded:
    df = pd.read_csv(uploaded)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Your data")
        st.dataframe(df, use_container_width=True)
    with col2:
        st.subheader("Quick metrics")
        numeric = df.select_dtypes("number")
        for c in numeric.columns:
            st.metric(c, f"{numeric[c].sum():,.0f}")

    st.divider()
    st.subheader("🤖 AI Insights")
    if st.button("Generate insights"):
        with st.spinner("Analysing with Claude…"):
            insights = get_ai_insights(summarise(df))
        st.write(insights)
else:
    st.info("Upload a CSV to begin. Try a file with columns like "
            "`product, location, units_sold, revenue`.")
