
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/ping")
def ping():
    return {"message": "pong"}


class characteristic(BaseModel):
     max_speed :int
     max_fuel_capcity : int



class Car(BaseModel):
    id: int
    brand: str
    model: str
    characteristic : characteristic
    
cars_database:list[cars]=[]

@app.post("/cars status_code= 201")
def car_crée (car:Car):
    if any (c.identiter == car.identiter for c in cars_database):
        raise
    
    cars_database.append(car)
    return car




cars_db = [
    {"id": 1, "brand": "Toyota", "model": "Corolla"},
    {"id": 2, "brand": "Tesla", "model": "Model S"},
]

cars_characteristics = {
    1: {"max_speed": 180, "max_fuel_capacity": 50},
   
}


@app.get("/cars")
def get_cars():
    return cars_database


@app.get("/cars/{id}")
def get_car(id: int):
    car = next((c for c in cars_database if c["id"] == id), None)
    if not car:
        raise HTTPException(status_code=404, detail=f"La voiture avec id {id} n’existe pas.")
    return car


@app.put("/cars/{id}/characteristics")
def update_characteristics(id: int, characteristics: Characteristic):
    if id not in [car["id"] for car in cars_database]:
        raise HTTPException(status_code=404, detail=f"Voiture avec id {id} introuvable.")
    
   
    cars_characteristics[id] = characteristics.dict()
    
   
    car = next(c for c in cars_database if c["id"] == id)
    return {"car": car, "characteristics": cars_characteristics[id]}
