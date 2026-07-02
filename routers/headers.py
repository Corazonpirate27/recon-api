from fastapi import APIRouter, Depends, security
from auth import verify_api_key
from models import HeaderResponse
import requests

router = APIRouter()

@router.get("/headers/{url:path}", response_model=HeaderResponse)
def audit_headers(url: str, key: str = Depends(verify_api_key)) -> HeaderResponse:
    response = requests.get(url, timeout=5)
    security_headers = ["X-Frame-Options", "Content-Security-Policy", "Strict-Transport-Security",
                        "X-Content-Type-Options", "Referrer-Policy", "Permissions-Policy"]
    found = {h: h in response.headers for h in security_headers}
    score = sum(found.values())
    return HeaderResponse(url=url, user_agent="ReconAPI/1.0", header_present=found, score=f"{score}/6")
