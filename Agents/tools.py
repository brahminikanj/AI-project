import requests


BASE_URL = "http://127.0.0.1:8085"

def get_employee(employee_id):
    response = requests.get(
        f"{BASE_URL}/employees/{employee_id}",
        timeout=10
    )


    if response.status_code == 200:
        employee = response.json()

        return {
            "EmployeeID": employee["EmployeeID"],
            "Name": employee["Name"],
            "department": employee["department"],
            "CTC": employee["CTC"]
        }

    return {"error": "Unable to retrieve employee"}


if __name__ == "__main__":
    print(get_employee(106))
