from fastapi import FastAPI, HTTPException
app = FastAPI()


@app.get("/employees") #get details
def get_employees(EmployeeID: int, Name: str, email: str, phone: str, department: str, CTC: float ):
    paras = {"EmployeeID": EmployeeID,
             "Name": Name,
             "email": email,
             "phone": phone,              "department": department,
              "CTC": CTC}
    return paras

EID = {
    101 : {"Name": "John",
    "email": "john@hotmail.com",
    "phone": "1234567890",
    "department": "IT",
    "CTC": 75000.0},
    102 : {"Name": "Sam",
    "email": "Sam@gmail.com",
    "phone": "7646897654",
    "department": "IT",
    "CTC": 86000.0},
    103 : {"Name": "Alex",
    "email": "Alex@yahoo.com",
    "phone": "7997654567",
    "department": "IT",
    "CTC": 98000.0}
    }


@app.get("/employees/{EmployeeID}") #retrive details using employee id
def get_employee(EmployeeID: int):
    print(EmployeeID)
    print(type(EmployeeID))
    if EmployeeID in EID:
       return EID[EmployeeID]
    else:
       raise HTTPException(
           status_code=404,
           detail='Invalid Employee ID'
            )
    

@app.post("/employees") #create new employee details
def create_employee(EmployeeID: int, Name: str, email: str, phone: str, department: str, CTC: float ):
    paras = {"EmployeeID": EmployeeID,
             "Name": Name,
             "email": email,
             "phone": phone,              "department": department,
              "CTC": CTC}
    print("Received EmployeeID:", EmployeeID)
    print("Existing Employee IDs:", EID.keys())
    print("Employee exists:", EmployeeID in EID)
    if EmployeeID in EID:
       raise HTTPException(
           status_code=409,
           detail='Employee ID already exists'
           )
    else:
        EID[EmployeeID] = paras
        return paras
    
@app.put("/employees/{EmployeeID}")
def update_employee(EmployeeID: int, Name: str, email: str, phone: str, department: str, CTC: float ):
    paras = {"EmployeeID": EmployeeID,
                 "Name": Name,
                 "email": email,
                 "phone": phone,              "department": department,
                  "CTC": CTC}
    if EmployeeID in EID:
        EID[EmployeeID] = paras
        return paras
    else:
        raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )

@app.delete("/employees/{EmployeeID}")
def delete_Employee(EmployeeID: int):
    if EmployeeID in EID:
        del EID[EmployeeID]# Delete the employee
        return {"message": "Employee deleted successfully",
        "EmployeeID": EmployeeID}
    else:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )



