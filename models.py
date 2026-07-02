from pydantic import BaseModel

class HealthResponse(BaseModel):
    status: str
    version: str

class DNSResponse(BaseModel):
    domain: str
    mx_records: list[str]
    ns_records: list[str]
    txt_records:list[str]
    error: str | None = None

class ScanResponse(BaseModel):
    ip: str
    open_ports: list[int]
    duration_ms: float
    error: str | None = None

class HeaderResponse(BaseModel):
    url : str
    user_agent: str
    header_present: dict[str, bool]
    score: str
    error: str | None = None

class LogsRequest(BaseModel):
     log_text: str

class LogsResponse(BaseModel):
     total_lines: int
     suspicious_ips: dict[str, int]
     error: str | None = None