from fastapi import FastAPI
from pydantic import BaseModel

# Initialize the FastAPI app
app = FastAPI()

# Request model
class NameRequest(BaseModel):
    name: str

# POST endpoint for greeting
@app.post("/greet")
def greet(request: NameRequest):
    return {"message": f"Hello, {request.name}!"}
