from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def home():
    return {"message": "URL shortener API is running!"}
