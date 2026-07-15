from fastapi import HTTPException
from sqlalchemy.orm import Session

import models
import schema


def create_department(db: Session, data: schema.DepartmentCreate) -> models.Department:
    department = models.Department(
        name=data.name,
        status=data.status,
        max_employees=data.max_employees
    )
    db.add(department)
    db.commit()
    db.refresh(department)
    return department


def get_department_by_id(db: Session, department_id: int) -> models.Department:
    department = (
        db.query(models.Department)
        .filter(models.Department.id == department_id)
        .first()
    )

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Phòng ban không tồn tại"
        )

    return department
