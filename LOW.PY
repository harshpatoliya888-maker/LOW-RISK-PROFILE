import streamlit as st
import pandas as pd
import plotly.express as px

# --- App Title ---
st.set_page_config(page_title="Investment Portfolio", page_icon="💹", layout="wide")
st.title("💹 Investment Portfolio Allocation - India")

# --- Data ---
data = {
    "Asset class": [
        "Equity (Large cap)",
        "Debt Instrument",
        "Bank deposit",
        "Sovereign gold bond",
        "Real estate",
        "Insurance and pension funds"
    ],
    "Risk level": [
        "Moderate risk",
        "Low risk",
        "Low risk",
        "Low risk",
        "High risk",
        "Low risk"
    ],
    "Expected annual return": [
        "10–12%",
        "7%",
        "7.5%",
        "5%",
        "15–20%",
        "6–8%"
    ],
    "Investment time horizon": [
        "3–5 years",
        "10 years",
        "10 years",
        "10–15 years",
        "3–5 years",
        "5–7 years"
    ],
    "Allocation (%)": [20, 30, 15, 20, 5, 10]
}

df = pd.DataFrame(data)

# --- Display Table ---
st.subheader("📊 Portfolio Overview")
st.dataframe(df, use_container_width=True)

# --- Pie Chart ---
fig = px.pie(df, names="Asset class", values="Allocation (%)",
             title="Portfolio Allocation by Asset Class",
             color_discrete_sequence=px.colors.qualitative.Set2)
st.plotly_chart(fig, use_container_width=True)

# --- Bar Chart for Returns ---
fig2 = px.bar(df, x="Asset class", y="Allocation (%)", color="Risk level",
              title="Asset Allocation by Risk Level",
              text="Allocation (%)", color_discrete_sequence=px.colors.qualitative.Safe)
st.plotly_chart(fig2, use_container_width=True)

# --- Summary ---
st.subheader("💡 Summary Insights")
st.markdown("""
- The portfolio is **diversified** across equity, debt, gold, and real estate.
- **Debt instruments and bank deposits (45%)** form the low-risk foundation.
- **Equity and real estate (25%)** add growth potential with higher expected returns.
- **Sovereign gold bonds (20%)** and **insurance/pension funds (10%)** provide long-term stability.
""")

st.success("✅ Portfolio visualization completed successfully!")

# --- Footer ---
st.markdown("---")
st.caption("Created with ❤️ using Streamlit & Plotly | Author: Harsh")
