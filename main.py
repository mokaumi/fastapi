from fastapi import FastAPI  # type: ignore[import]

app = FastAPI()


@app.get("/")
def root():
    return{"message": "Salamatu, sweet mummy!"}


@app.get("/items/{iteem_id}")
def get_item(item_id: int, name: str = "unknown"):
    return {"item_id": item_id, "name": name}
