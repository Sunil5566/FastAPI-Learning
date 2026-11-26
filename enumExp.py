from enum import StrEnum
from fastapi import FastAPI

app = FastAPI()

class OrderStatus(StrEnum):
    pending = "pending"
    processing = "processing"
    delivered = "delivered"

@app.get("/order/{status}")
def get_order(status: OrderStatus):
    return {"order status": status}
    
