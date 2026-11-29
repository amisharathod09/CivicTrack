
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.models.user import User
from app.services.ai_service import improve_complaint
from app.utils.auth_dependencies import get_current_user


router = APIRouter(
    prefix="/ai",
    tags=["AI Assistant"]
)


class ComplaintImproveRequest(BaseModel):
    description: str = Field(
        min_length=10,
        max_length=2000
    )


@router.post("/improve-complaint")
def improve_complaint_description(
    request: ComplaintImproveRequest,
    current_user: User = Depends(get_current_user)
):
    try:
        improved_description = improve_complaint(request.description)

        return {
            "success": True,
            "original_description": request.description,
            "improved_description": improved_description
        }

    except ValueError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="AI service is temporarily unavailable. Please try again."
        )
