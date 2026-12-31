from fastapi import FastAPI

app = FastAPI()

items = ['orange', 'apple', 'brocolli', 'buah naga jir']

@app.get("/")
async def root():
    return {"message": "hello world"}

@app.get("/items/{items_id}")
async def read_item(items_id: int):
    return {"items value": items[items_id]}