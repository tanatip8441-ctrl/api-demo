from fastapi import FastAPI
app = FastAPI()
todo = []
@app.get("/todos")
async def get_todos():
    hulu = list(set(todo))
    return hulu