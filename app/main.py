from fastapi import FastAPI

app = FastAPI(title="UOIP Backend")

@app.get("/")
def health_check():
    return {"status": "ok"}
