from sqlalchemy import Column, Integer, String, Numeric
from database import Base

class EmployeeModel(Base):
    __tablename__ = "employees"

    EmployeeID = Column(Integer, primary_key=True, autoincrement=False)
    Name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False)
    phone = Column(String(10), nullable=False)
    department = Column(String(50), nullable=False)
    CTC = Column(Numeric(12, 2), nullable=False)