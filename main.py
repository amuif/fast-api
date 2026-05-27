from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def main():
    return {"message":"Main page"}

@app.get("/health")
def health():
    return {"status":"OK"}
