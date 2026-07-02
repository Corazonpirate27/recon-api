from fastapi import APIRouter , Depends
from auth import verify_api_key
from models import ScanResponse
import socket
import time
from concurrent.futures import ThreadPoolExecutor

router = APIRouter()

def scan_port(ip: str, port: int) -> bool:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((ip, port))
        return result == 0
    except Exception:
        return False

@router.get("/scan/{ip}" , response_model=ScanResponse)
def run_scan(ip: str, key: str = Depends(verify_api_key)) ->ScanResponse:
    start = time.time()
    common_ports = [21, 22, 23, 25, 53, 80, 443, 3306, 8080, 8443]
    open_ports = []

    with ThreadPoolExecutor(max_workers=50) as executor:
        result =executor.map(lambda p: (p, scan_port(ip, p)), common_ports)

    for port, is_open in result:
            if is_open:
                open_ports.append(port)

    duration_ms = (time.time() - start) * 1000
    return ScanResponse(ip=ip, open_ports=open_ports, duration_ms=duration_ms)
