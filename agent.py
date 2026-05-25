import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

def get_llm():
    # Make sure GEMINI_API_KEY is set in .env
    return ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.2)

def evaluate_scenario(scenario: str, context: str):
    llm = get_llm()
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an expert strict HR and Compliance Officer at OpenTech.
You will evaluate a given scenario against the provided official company policy excerpts.
Determine if the scenario is COMPLIANT, NON_COMPLIANT, or REQUIRES_REVIEW.
Also determine a Risk Level (LOW, MEDIUM, HIGH).

Output your evaluation strictly in the following JSON format:
{{
    "status": "COMPLIANT" | "NON_COMPLIANT" | "REQUIRES_REVIEW",
    "risk_level": "LOW" | "MEDIUM" | "HIGH",
    "reasoning": "A brief explanation of why this decision was made.",
    "citations": ["Quote from the policy that justifies the decision"]
}}
"""),
        ("user", "Policy Excerpts:\n{context}\n\nScenario to evaluate:\n{scenario}")
    ])
    
    chain = prompt | llm
    response = chain.invoke({"context": context, "scenario": scenario})
    
    try:
        # Sometimes LLM outputs json in markdown blocks, let's strip it if so
        clean_json = response.content.strip()
        if clean_json.startswith("```json"):
            clean_json = clean_json[7:-3].strip()
        elif clean_json.startswith("```"):
            clean_json = clean_json[3:-3].strip()
            
        result = json.loads(clean_json)
        return result
    except Exception as e:
        print(f"Error parsing JSON: {e}")
        print("Raw response:", response.content)
        return {
            "status": "ERROR",
            "risk_level": "HIGH",
            "reasoning": "Failed to parse evaluation.",
            "citations": []
        }
