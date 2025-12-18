from fastapi import FastAPI

app = FastAPI(title="Beginner FastAPI App")

@app.get("/")
def read_root():
    return {"message": "Hello World"}
