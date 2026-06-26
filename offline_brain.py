import pandas as pd
import ollama

# 1. Load the anomalies from the CSV file sitting in this folder
try:
    df_alerts = pd.read_csv("NOC_Critical_Alerts_Report.csv")
except FileNotFoundError:
    print("Alert report not found. Please make sure the CSV is in the same folder.")
    exit()

# 2. Define how to talk to your offline AI
def generate_local_ai_diagnostic(timestamp, actual, safe_limit):
    overage = actual - safe_limit
    
    # This is the prompt sent directly to your laptop's memory, NOT the internet
    prompt = f"""
    You are an expert Network Operations Copilot. 
    Analyze this traffic anomaly and give a 2-sentence diagnosis.
    - Time: {timestamp}
    - Traffic: {actual:.1f} Gbps (Threshold was {safe_limit:.1f} Gbps)
    """
    
    try:
        # Calls the local Llama 3 model you downloaded
        response = ollama.generate(model='llama3', prompt=prompt)
        return response['response'].strip()
    except Exception as e:
        return f"Local AI Error: Make sure Ollama is running! Error details: {e}"

# 3. Read the data and generate the tickets!
print("=" * 60)
print("🤖 LOCAL OFFLINE AI COPILOT INITIALIZING...".center(60))
print("=" * 60 + "\n")

for index, row in df_alerts.iterrows():
    print(f"🎫 TICKET ID: NET-ERR-{index}")
    print(f"🕒 TIMESTAMP: {row['Timestamp']}")
    print(f"📈 METRICS:   Traffic spiked to {row['Actual_Traffic_Gbps']:.1f} Gbps")
    print("⏳ AI is thinking locally...\n")
    
    # Ask the local AI
    ai_analysis = generate_local_ai_diagnostic(row['Timestamp'], row['Actual_Traffic_Gbps'], row['Max_Safe_Limit_Gbps'])
    
    print(f"🧠 DIAGNOSIS:\n{ai_analysis}")
    print("-" * 60)