from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, Beenash FastAPI!"}

@app.get("/greet")
def greet():
    return {"message": "Hello"}