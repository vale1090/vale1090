from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.domain import validate_domain
from app.db.session import get_db
from app.models.scan import ScanResult
from app.models.user import User
from app.schemas.scan import ScanRequest, ScanResponse
from app.services.safe_scan import perform_safe_scan

router = APIRouter(prefix="/scans", tags=["scans"])


@router.post("/safe", response_model=ScanResponse, status_code=status.HTTP_201_CREATED)
def safe_scan(payload: ScanRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    try:
        domain = validate_domain(payload.domain)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    scan_data = perform_safe_scan(domain)
    result = ScanResult(user_id=current_user.id, domain=domain, status="completed", result=scan_data)
    db.add(result)
    db.commit()
    db.refresh(result)
    return result
