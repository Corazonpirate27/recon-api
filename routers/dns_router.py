from fastapi import APIRouter, Depends
from auth import verify_api_key
from models import DNSResponse
import dns.resolver

router = APIRouter()


@router.get("/dns/{domain}", response_model=DNSResponse)
def get_dns(domain: str, key: str = Depends(verify_api_key)) -> DNSResponse:
    try:
        mx = dns.resolver.resolve(domain, "MX")
        ns = dns.resolver.resolve(domain, "NS")
        txt = dns.resolver.resolve(domain, "TXT")

        mx_list = [str(r) for r in mx]
        ns_list = [str(r) for r in ns]
        txt_list = [str(r) for r in txt]

        return DNSResponse(domain=domain, mx_records=mx_list, ns_records=ns_list, txt_records=txt_list)
    except Exception as e:
        return DNSResponse(domain=domain, mx_records=[], ns_records=[], txt_records=[], error=str(e))