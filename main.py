from fastapi import FastAPI
from routers import dns_router, scanner, headers, logs
app = FastAPI(title="Full Recon API")
app.include_router(dns_router.router)
app.include_router(scanner.router)
app.include_router(headers.router)
app.include_router(logs.router)