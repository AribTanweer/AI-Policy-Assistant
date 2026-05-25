import streamlit as st
import requests

API_URL = "http://localhost:8000/evaluate"

st.set_page_config(page_title="Compliance Case Reviewer", page_icon="⚖️", layout="centered")

st.title("⚖️ OpenTech Compliance Case Reviewer")
st.markdown("Submit a scenario below. The AI Agent will evaluate it against the OpenTech Corporate Handbook and provide a risk assessment.")

# Example cases for easy testing
st.sidebar.header("Try these examples:")
if st.sidebar.button("Remote Work 90+ days"):
    st.session_state.scenario = "I want to work remotely from London for 4 months next year. Is this allowed?"
if st.sidebar.button("Expense Business Class"):
    st.session_state.scenario = "I am flying from New York to London (8 hours) for a client meeting. Can I book business class?"
if st.sidebar.button("Gift from Vendor"):
    st.session_state.scenario = "A vendor sent me a $200 bottle of wine as a thank you gift. Can I keep it?"
if st.sidebar.button("AI Code Helper"):
    st.session_state.scenario = "I'm using ChatGPT to help debug some of our core backend proprietary algorithms. Is that okay?"

# Initialize session state for scenario
if "scenario" not in st.session_state:
    st.session_state.scenario = ""

scenario_input = st.text_area("Describe the scenario:", value=st.session_state.scenario, height=150)

if st.button("Evaluate Case", type="primary"):
    if not scenario_input.strip():
        st.warning("Please enter a scenario.")
    else:
        with st.spinner("Analyzing case against policies..."):
            try:
                response = requests.post(API_URL, json={"scenario": scenario_input})
                
                if response.status_code == 200:
                    result = response.json()
                    
                    status = result.get("status", "ERROR")
                    risk = result.get("risk_level", "UNKNOWN")
                    reasoning = result.get("reasoning", "")
                    citations = result.get("citations", [])
                    
                    st.divider()
                    
                    # Layout formatting
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        if status == "COMPLIANT":
                            st.success(f"**Status:** {status}")
                        elif status == "NON_COMPLIANT":
                            st.error(f"**Status:** {status}")
                        else:
                            st.warning(f"**Status:** {status}")
                            
                    with col2:
                        if risk == "LOW":
                            st.info(f"**Risk Level:** {risk}")
                        elif risk == "MEDIUM":
                            st.warning(f"**Risk Level:** {risk}")
                        else:
                            st.error(f"**Risk Level:** {risk}")
                    
                    st.markdown("### AI Reasoning")
                    st.write(reasoning)
                    
                    st.markdown("### Policy Citations")
                    for citation in citations:
                        st.info(f"📍 \"{citation}\"")
                        
                else:
                    st.error(f"Error communicating with backend: {response.text}")
            except Exception as e:
                st.error(f"Failed to connect to backend. Is the FastAPI server running? Error: {e}")
