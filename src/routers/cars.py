import sqlite3
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from database.connection import get_db

router = APIRouter(
    tags=["cars"]
)

class CarCreate(BaseModel):
    car_id: int
    name: str
    company: str
    type: str
    manufacturing_year: int
    horsepower: int

class CarUpdate(BaseModel):
    name: str
    company: str
    type: str
    manufacturing_year: int
    horsepower: int

class CarHorsepowerPatch(BaseModel):
    horsepower: int

@router.get("/cars")
def get_cars(connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM cars;")
    cars = cursor.fetchall()
    return [dict(car) for car in cars]


@router.get("/cars/{car_id}")
def get_car(car_id: int, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM cars WHERE car_id = ?;", (car_id,))
    car = cursor.fetchone()
    if car is None:
        raise HTTPException(status_code=404, detail="Car not found.")
    return dict(car)


@router.post("/cars", status_code=201)
def add_a_new_car(car: CarCreate, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    try:
        cursor.execute("INSERT INTO cars (car_id, name, company, type, manufacturing_year, horsepower) VALUES (?, ?, ?, ?, ?, ?);",(car.car_id,car.name,car.company,car.type,car.manufacturing_year,car.horsepower))
        connection.commit()
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail="Car with this ID already exists.")
    return {"message": "Car added successfully."}


@router.put("/cars/{car_id}")
def update_car(car_id: int, car: CarUpdate, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("UPDATE cars SET name = ?, company = ?, type = ?, manufacturing_year = ?, horsepower = ? WHERE car_id = ?;",(car.name,car.company,car.type,car.manufacturing_year,car.horsepower, car_id))
    connection.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Car not found.")
    return {"message": "Car updated successfully."}


@router.patch("/cars/hp/{car_id}")
def patch_car(car_id: int,car: CarHorsepowerPatch,connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("UPDATE cars SET horsepower = ? WHERE car_id = ?;",(car.horsepower, car_id))
    connection.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Car not found.")
    return {"message": "Horsepower updated successfully."}


@router.delete("/cars/{car_id}")
def delete_car(car_id: int, connection: sqlite3.Connection = Depends(get_db)):
    cursor = connection.cursor()
    cursor.execute("DELETE FROM cars WHERE car_id = ?;", (car_id,))
    connection.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Car not found.")
    return {"message": "Car deleted successfully."}