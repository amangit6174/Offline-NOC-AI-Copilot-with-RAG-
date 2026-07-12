# 🛡️ Air-Gapped Predictive NOC Copilot (with RAG)

## 📌 Overview
The **Air-Gapped Predictive NOC Copilot** is a highly secure, 100% offline automated Network Operations Center (NOC) assistant. Built for the ISRO Bharatiya Antariksh Hackathon, this tool proactively predicts SD-WAN/MPLS network failures and provides hallucination-free Root Cause Analysis (RCA) using a local Llama 3 Large Language Model and Retrieval-Augmented Generation (RAG).

## ✨ Key Features
* **Predictive Telemetry Engine:** Utilizes Meta Prophet to forecast traffic spikes, interface saturation, and latency drift in real-time.
* **Automated Anomaly Detection:** Dynamically calculates 95% confidence intervals, flagging only statistically significant deviations to reduce "alert fatigue".
* **On-Premises LLM Copilot:** Powered by a quantized Llama 3 (8B) model running via Ollama, completely disconnected from the internet.
* **Zero-Cloud RAG Knowledge Base:** Instant semantic search of internal topology maps and runbooks using local embeddings (ChromaDB).
* **Interactive NOC Dashboard:** A streamlined Streamlit web interface that correlates alerts and provides one-click AI diagnostics.

## 🛠️ Technology Stack
* **Language:** Python
* **Machine Learning:** Meta Prophet, Pandas
* **LLM & AI:** Meta Llama 3 (via Ollama), LangChain, Nomic-Embed-Text
* **Vector Database:** ChromaDB
* **Frontend:** Streamlit

## 🚀 How to Run Locally

### 1. Prerequisites
* Install [Python 3.9+](https://www.python.org/downloads/)
* Install [Ollama](https://ollama.com/) and pull the required models:
  ```bash
  ollama pull llama3
  ollama pull nomic-embed-text


---

# 👥 Contributors

- **Aman Verma**
- **Amritesh Kumar**
- **Arpit Soni**

**B.Tech, Mining Engineering**  
**Indian Institute of Technology (BHU), Varanasi**
