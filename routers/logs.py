from auth import verify_api_key
from fastapi import APIRouter , Depends
from models import LogsResponse
import re
from collections import Counter

router = APIRouter()

@router.post("/logs", response_model=LogsResponse)

def analyze_logs(logs: list[str], key: str = Depends(verify_api_key)) -> LogsResponse:
    ip_pattern = re.compile(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}")
    suspicious = Counter(ip_pattern.findall(" ".join(logs)))
    flagged = {ip: count for ip, count in suspicious.items() if count >= 10}
    threat_level = "high" if flagged else "low"
    return LogsResponse(total_lines=len(logs), suspicious_ips=flagged, threat_level=threat_level)
