from fastapi import FastAPI

app = FastAPI(title="Ghizlane Project")

@app.get("/")
def root():
    return {"message": "Hello from Ecom GCP Lab 🚀"}

@app.get("/health")
def health():
    return {"status": "ok"}

