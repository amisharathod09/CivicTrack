
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.category import Category
from app.models.department import Department
from app.models.location import Location
from app.models.user import User
from app.services.priority_service import predict_priority
from app.utils.auth_dependencies import require_roles


router = APIRouter(
    prefix="/ml",
    tags=["Machine Learning"]
)


class PriorityPredictionRequest(BaseModel):
    title: str = Field(min_length=3, max_length=255)
    description: str = Field(min_length=10, max_length=2000)
    category_id: int = Field(gt=0)
    location_id: int = Field(gt=0)


@router.post("/predict-priority")
def predict_complaint_priority(
    request: PriorityPredictionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("citizen"))
):
    # Find the active category
    category = db.scalar(
        select(Category).where(
            Category.category_id == request.category_id,
            Category.is_active.is_(True)
        )
    )

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Invalid or inactive complaint category."
        )

    # Find the department
    department = db.scalar(
        select(Department).where(
            Department.department_id == category.department_id
        )
    )

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Department not found."
        )

    # Find the location
    location = db.scalar(
        select(Location).where(
            Location.location_id == request.location_id
        )
    )

    if location is None:
        raise HTTPException(
            status_code=404,
            detail="Location not found."
        )

    try:
        result = predict_priority(
            title=request.title,
            description=request.description,
            category_name=category.category_name,
            department_name=department.department_name,
            area=location.area
        )

        return {
            "success": True,
            "original_priority": category.default_priority,
            **result
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Priority prediction is temporarily unavailable."
        )
