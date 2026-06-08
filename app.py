import streamlit as st
from modules.search import keyword_search

st.set_page_config(page_title="IncidentIQ", layout="wide")

st.title("🧠 IncidentIQ - AI Incident Response System")

st.write("Search past incidents using smart matching")

query = st.text_input("Enter incident query")

if query:
    results = keyword_search(query)

    if results.empty:
        st.warning("No incidents found")
    else:
        st.success(f"Found {len(results)} results")

        for _, row in results.iterrows():
            st.subheader(row["title"])
            st.write("📄 Description:", row["description"])
            st.write("⚠️ Severity:", row["severity"])
            st.write("🔍 Root Cause:", row["root_cause"])
            st.write("🛠️ Resolution:", row["resolution"])
            st.divider()