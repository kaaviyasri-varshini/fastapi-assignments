from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI(docs_url="/docs")

class Item(BaseModel):
    name: str
    price: float

@app.post("/items/")
def create_item(item: Item):
    return item


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8014)