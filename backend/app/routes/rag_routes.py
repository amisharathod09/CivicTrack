
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.models.user import User
from app.services.rag_service import ask_civictrack_assistant
from app.utils.auth_dependencies import get_current_user
import logging
logger = logging.getLogger(__name__)
router = APIRouter(
    prefix="/rag",
    tags=["Civic Information Assistant"]
)


class CivicQuestionRequest(BaseModel):
    question: str = Field(
        min_length=3,
        max_length=1000
    )


@router.post("/ask")
def ask_civic_question(
    request: CivicQuestionRequest,
    current_user: User = Depends(get_current_user)
):
    try:
        answer = ask_civictrack_assistant(request.question)

        return {
            "success": True,
            "question": request.question,
            "answer": answer
        }

    except ValueError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    except Exception as error:
        logger.exception("Civic Information Assistant failed")

        raise HTTPException(
            status_code=502,
            detail="Civic Information Assistant is temporarily unavailable."
        )
