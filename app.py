from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to home page."}

@app.get("/items/{item_id}")
async def read_item(item_id : int):
    return{"item_id":item_id}

    
    