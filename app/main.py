from fastapi import FastAPI

app = FastAPI(title="Help Desk API")

@app.get('/')
async def homepage():
    return 'Hello Worlds!'

@app.get('/health')
def health():
    return {"status" : "ok"}