from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models
import schema
import department_service
import employee_service
from database import engine, Base, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Department Employee API")


@app.post(
    "/departments",
    response_model=schema.DepartmentResponse,
    status_code=201
)
def create_department(
    data: schema.DepartmentCreate,
    db: Session = Depends(get_db)
):
    return department_service.create_department(db, data)


@app.get(
    "/departments/{department_id}",
    response_model=schema.DepartmentDetailResponse
)
def get_department_detail(
    department_id: int,
    db: Session = Depends(get_db)
):
    return department_service.get_department_by_id(db, department_id)


@app.post(
    "/employees",
    response_model=schema.EmployeeResponse,
    status_code=201
)
def create_employee(
    data: schema.EmployeeCreate,
    db: Session = Depends(get_db)
):
    return employee_service.create_employee(db, data)
