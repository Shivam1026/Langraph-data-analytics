from fastapi import FastAPI, HTTPException
from app.schemas import GenerateRequest, GenerateResponse
from graph.workflow import workflow
from config.settings import get_settings

app = FastAPI(title="LangGraph AI Application")
settings = get_settings()

@app.post("/generate", response_model=GenerateResponse)
async def generate_text(request: GenerateRequest):
    try:
        # Initialize state
        initial_state = {
            "input": request.prompt,
            "output": "",
            "steps": []
        }
        
        # Invoke LangGraph workflow
        result = workflow.invoke(initial_state)
        
        return GenerateResponse(
            input=result["input"],
            output=result["output"],
            steps=result["steps"],
            model=settings.model_name
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model": settings.model_name}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
