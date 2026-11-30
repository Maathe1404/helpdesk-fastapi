from fastapi import FastAPI

app = FastAPI()

# Para executar o programar use: uvicorn main:app --reload

@app.get('/')
def homepage():
    return 'Hello World!'