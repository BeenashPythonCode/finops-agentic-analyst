# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent1 import ai_calculator
from agent2 import ai_table_agent

app = FastAPI(title="Multi-Agent FastAPI Example")

# Request model
class AgentRequest(BaseModel):
    text: str

# Agent 1 endpoint
@app.post("/agent1")
def run_agent1(request: AgentRequest):
    try:
        result = ai_calculator(request.text)
        return {"agent": "Agent 1", "input": request.text, "output": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Agent 2 endpoint
@app.post("/agent2")
def run_agent2(request: AgentRequest):
    try:
        result = ai_table_agent(request.text)
        return {"agent": "Agent 2", "input": request.text, "output": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Optional: Combined endpoint
@app.post("/combined")
def run_both_agents(request: AgentRequest):
    try:
        result1 = ai_calculator(request.text)
        print(result1)
        result2 = ai_table_agent(result1)
        return {
            "agent1_output": result1,
            "agent2_output": result2
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
