from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google.cloud import aiplatform

app = FastAPI()

class CodeRequest(BaseModel):
    code: str

@app.post("/api/review")
async def review_code(request: CodeRequest):
    try:
        aiplatform.init(project="your-project-id", location="us-central1")
        model = aiplatform.GenerativeModel("gemini-pro")

        prompt = f"""Review this code and provide suggestions for improvements, potential bugs, and best practices:

{request.code}

Provide your review in a structured format with:
1. Issues Found
2. Suggestions
3. Overall Rating (1-10)
"""
        response = model.generate_content(prompt)

        return {"review": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
