from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Optional
from fastapi import Depends
from sqlalchemy.orm import Session
from database import get_db
from models import EmployeeModel

app = FastAPI()

class EmployeeBase(BaseModel):# Define the five employee fields
    Name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    phone: str = Field(pattern=r"^[0-9]{10}$")
    department: str = Field(min_length=2, max_length=50)
    CTC: float = Field(gt=0)

class Employee(EmployeeBase):
    EmployeeID: int = Field(ge=101)

class EmployeeUpdate(EmployeeBase):
    pass 



class EmployeePatch(BaseModel):
    Name: Optional[str] = Field(default=None, min_length=2, max_length=100)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(default=None, pattern=r"^[0-9]{10}$")
    department: Optional[str] = Field(default=None, min_length=2, max_length=50)
    CTC: Optional[float] = Field(default=None, gt=0)
    @field_validator("Name", "email", "phone", "department", "CTC")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Employee fields cannot be null")
        return value


@app.get("/employees")
def get_employees(db: Session = Depends(get_db)):
    employees = db.query(EmployeeModel).all()
    return employees



@app.get("/employees/{EmployeeID}")
def get_employee(EmployeeID: int, db: Session = Depends(get_db)):
    employee = db.query(EmployeeModel).filter(
        EmployeeModel.EmployeeID == EmployeeID
    ).first()

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee
    

@app.post("/employees", status_code=201)
def create_employee(employee: Employee, db: Session = Depends(get_db)):

    existing_employee = db.query(EmployeeModel).filter(
        EmployeeModel.EmployeeID == employee.EmployeeID
    ).first()

    if existing_employee:
        raise HTTPException(
            status_code=409,
            detail="Employee already exists"
        )

    new_employee = EmployeeModel(**employee.model_dump())

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee
    
@app.put("/employees/{EmployeeID}")
def update_employee(
    EmployeeID: int,
    employee: EmployeeUpdate,
    db: Session = Depends(get_db)
):
    existing_employee = db.query(EmployeeModel).filter(
        EmployeeModel.EmployeeID == EmployeeID
    ).first()

    if existing_employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    for key, value in employee.model_dump().items():
        setattr(existing_employee, key, value)

    db.commit()
    db.refresh(existing_employee)

    return existing_employee

@app.patch("/employees/{EmployeeID}")
def patch_employee(
    EmployeeID: int,
    employee: EmployeePatch,
    db: Session = Depends(get_db)
):
    existing_employee = db.query(EmployeeModel).filter(
        EmployeeModel.EmployeeID == EmployeeID
    ).first()

    if existing_employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    for key, value in employee.model_dump(exclude_unset=True).items():
        setattr(existing_employee, key, value)

    db.commit()
    db.refresh(existing_employee)

    return existing_employee


@app.delete("/employees/{EmployeeID}")
def delete_employee(
    EmployeeID: int,
    db: Session = Depends(get_db)
):
    existing_employee = db.query(EmployeeModel).filter(
        EmployeeModel.EmployeeID == EmployeeID
    ).first()

    if existing_employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    db.delete(existing_employee)
    db.commit()

    return {
        "message": "Employee deleted successfully",
        "EmployeeID": EmployeeID
    }


