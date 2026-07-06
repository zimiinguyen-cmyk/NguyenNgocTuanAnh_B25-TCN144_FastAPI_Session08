from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

carriers = [
    {"id": 1, "code": "GHN", "name": "Giao Hang Nhanh", "max_weight_capacity": 5000, "status": "ACTIVE"},
    {"id": 2, "code": "GHTK", "name": "Giao Hang Tiet Kiem", "max_weight_capacity": 3000, "status": "ACTIVE"},
    {"id": 3, "code": "VTP", "name": "Viettel Post", "max_weight_capacity": 10000, "status": "SUSPENDED"}
]

shipments = [
    {
        "id": 1,
        "carrier_id": 1,
        "order_reference": "ORD-2026-001",
        "total_weight": 4200,
        "dispatch_date": "2026-07-01",
        "shift": "MORNING"
    }
]

class Carrier(BaseModel):
    id: int
    code: str
    name: str
    max_weight_capacity: int
    status: str

class Shipment(BaseModel):
    id: int
    carrier_id: int
    order_reference: str
    total_weight: int
    dispatch_date: str
    shift: str

@app.post('/carriers')
def create_carrier(carrier: Carrier):
    for c in carriers:
        if c["code"] == carrier.code:
            raise HTTPException(status_code = 400, detail = "Mã đã tồn tại!")
        
    carriers.append({
        "id": carrier.id,
        "code": carrier.code,
        "name": carrier.name,
        "max_weight_capacity": carrier.max_weight_capacity,
        "status": carrier.status
    })
    return carrier

@app.get('/carriers')
def get_carrier(keyword: str = "", status: str = "", min_weight: int = 0):
    hehe = []
    for c in carriers:
        if keyword != "":
            if keyword not in c["code"] and keyword not in c["name"]:
                continue
        if status != "":
            if status != c["status"]:
                continue
        if min_weight != "":
            if min_weight > c["max_weight_capacity"]:
                continue
        hehe.append(c)
    return hehe

@app.get('/carriers/{carrier_id}')
def get_carrier_id(carrier_id: int):
    for c in carriers:
        if c["id"] == carrier_id:
            return c
    raise HTTPException(status_code = 400, detail = "Không tìm thấy mã!")

@app.put('/carriers/{carrier_id}')
def put_carrier_id(carrier_id: int, carrier: Carrier):
    for c in carriers:
        if c["id"] != carrier_id:
            raise HTTPException(status_code = 400, detail = "Không tìm thấy mã!")
    for i, c in enumerate(carriers):
        if c["id"] == carrier:
            carriers[i] = {
                "id": carrier_id,
                "code": carrier.code,
                "name": carrier.name,
                "max_weight_capacity": carrier.max_weight_capacity,
                "status": carrier.status
            }
            return carriers[i]
    raise HTTPException(status_code = 404, detail = "Lỗi nhà mạng!")

@app.delete('/carriers/{carrier_id}')
def delete_carrier_id(carrier_id: int):
    for i, c in carriers:
        if c["id"] == carrier_id:
            carriers.pop[i]
            return {"message": "Xóa thành công!"}
    raise HTTPException(status_code = 404, detail = "Lỗi nhà mạng!")

@app.post('/shipments')
def create_shipment(shipment: Shipment):
    for s in shipments:
        if s["carrier_id"] == shipment.carrier_id and s["dispatch_date"] == shipment.dispatch_date and s["shift"] == shipment.shift:
            raise HTTPException(status_code = 400, detail = "Mã đã tồn tại!")
    new_id = len(shipments) + 1
    new_shipment = {
        "id": new_id,
        "carrier_id": shipment.carrier_id,
        "order_reference": shipment.order_reference,
        "total_weight": shipment.total_weight,
        "dispatch_date": shipment.dispatch_date,
        "shift": shipment.shift
    }
    shipments.append(new_shipment)
    return new_shipment

@app.get('/shipments')
def get_shipments():
    return shipments