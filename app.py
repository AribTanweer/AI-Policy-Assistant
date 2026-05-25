from fastapi import FastAPI
from pydantic import BaseModel
from rag_engine import get_vector_store
from agent import evaluate_scenario

app = FastAPI(title="OpenTech Compliance API")

class ScenarioRequest(BaseModel):
    scenario: str

@app.post("/evaluate")
def evaluate(request: ScenarioRequest):
    # 1. Get vector store
    vector_store = get_vector_store()
    
    # 2. Retrieve relevant policy documents
    docs = vector_store.similarity_search(request.scenario, k=3)
    
    # Extract text from documents
    context_text = "\n\n".join([doc.page_content for doc in docs])
    
    # 3. Evaluate the scenario using LLM
    result = evaluate_scenario(request.scenario, context_text)
    
    return result

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
