import streamlit as st
import pandas as pd
import ollama
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings

# Configure the page layout
st.set_page_config(page_title="NOC AI Copilot", page_icon="🤖", layout="wide")

# Dashboard Header
st.title("🤖 Offline NOC AI Copilot (with RAG)")
st.markdown("Automated Anomaly Detection & Local Root Cause Analysis (Powered by Llama 3 + Local Runbooks)")
st.divider()

# Load RAG Vector Database
@st.cache_resource
def load_rag_db():
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    try:
        return Chroma(persist_directory="./local_db", embedding_function=embeddings)
    except Exception:
        return None

vectorstore = load_rag_db()

# Load the alerts data
@st.cache_data
def load_data():
    try:
        return pd.read_csv("NOC_Critical_Alerts_Report.csv")
    except FileNotFoundError:
        return None

df_alerts = load_data()

if df_alerts is None:
    st.error("No alert data found! Please ensure 'NOC_Critical_Alerts_Report.csv' is in this folder.")
else:
    # Sidebar Summary
    st.sidebar.header("System Status")
    st.sidebar.success("🟢 Local Offline AI Active")
    if vectorstore:
        st.sidebar.success("📚 RAG Database Connected")
    else:
        st.sidebar.error("❌ RAG Database Missing")
    st.sidebar.warning(f"⚠️ {len(df_alerts)} Anomalies Detected")
    
    # Layout with columns
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Raw Telemetry Alerts")
        st.dataframe(df_alerts, use_container_width=True)
        
    with col2:
        st.subheader("Copilot Incident Tickets")
        
        # Create an interactive ticket for every anomaly
        for index, row in df_alerts.iterrows():
            overage = row['Actual_Traffic_Gbps'] - row['Max_Safe_Limit_Gbps']
            
            with st.expander(f"🚨 TICKET: NET-ERR-{index} | {row['Timestamp']}", expanded=False):
                st.markdown(f"**Metrics:** {row['Actual_Traffic_Gbps']:.1f} Gbps (Exceeded limit by {overage:.1f} Gbps)")
                
                # Interactive button to trigger the local AI + RAG
                if st.button(f"🧠 Ask AI to Diagnose Ticket {index}", key=f"btn_{index}"):
                    with st.spinner("Searching internal runbooks and analyzing telemetry locally..."):
                        
                        # 1. RAG Search: Find the relevant runbook instructions
                        rag_context = "No specific runbook context found."
                        if vectorstore:
                            search_query = f"traffic spike over 100 Gbps or routing issue"
                            docs = vectorstore.similarity_search(search_query, k=1)
                            if docs:
                                rag_context = docs[0].page_content

                        # 2. Build the strict AI Prompt with the retrieved Context
                        prompt = f"""
                        You are an expert Network Operations Copilot. 
                        Analyze the telemetry below and strictly follow the "Required Action" from the INTERNAL RUNBOOK to formulate your 2-sentence diagnosis.
                        
                        [TELEMETRY]
                        - Time: {row['Timestamp']}
                        - Traffic: {row['Actual_Traffic_Gbps']:.1f} Gbps (Threshold: {row['Max_Safe_Limit_Gbps']:.1f} Gbps)
                        
                        [INTERNAL RUNBOOK CONTEXT]
                        {rag_context}
                        """
                        
                        try:
                            # 3. Generate response from local Llama 3
                            response = ollama.generate(model='llama3', prompt=prompt)
                            st.success("✅ " + response['response'].strip())
                            
                            with st.expander("Show Retrieved RAG Context"):
                                st.caption(rag_context)
                                
                        except Exception as e:
                            st.error(f"Local AI Error: Make sure Ollama is running! Error details: {e}")