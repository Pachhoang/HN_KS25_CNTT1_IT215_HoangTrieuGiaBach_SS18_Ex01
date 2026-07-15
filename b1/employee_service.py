from fastapi import HTTPException
from sqlalchemy.orm import Session

import models
import schema
from department_service import get_department_by_id


def create_employee(db: Session, data: schema.EmployeeCreate) -> models.Employee:
    department = get_department_by_id(db, data.department_id)

    if department.status == "INACTIVE":
        raise HTTPException(
            status_code=400,
            detail="Phòng ban đã ngừng hoạt động"
        )

    current_count = (
        db.query(models.Employee)
        .filter(models.Employee.department_id == data.department_id)
        .count()
    )

    if current_count >= department.max_employees:
        raise HTTPException(
            status_code=400,
            detail="Phòng ban đã đủ nhân viên"
        )

    duplicate_employee = (
        db.query(models.Employee)
        .filter(models.Employee.employee_code == data.employee_code)
        .first()
    )

    if duplicate_employee:
        raise HTTPException(
            status_code=400,
            detail="Mã nhân viên đã tồn tại"
        )

    employee = models.Employee(
        employee_code=data.employee_code,
        full_name=data.full_name,
        department_id=data.department_id
    )

    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee
