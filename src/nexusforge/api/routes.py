from uuid import uuid4
from fastapi import APIRouter, Header, HTTPException
from nexusforge.domain.schemas import IngestionRequest, IngestionAccepted
from nexusforge.application.ingestion import build_ingestion

router = APIRouter(prefix="/v1")

@router.post("/ingestions", response_model=IngestionAccepted, status_code=202, tags=["ingestion"])
async def create_ingestion(payload: IngestionRequest, x_tenant_id: str = Header(...), idempotency_key: str = Header(...)):
    if not x_tenant_id.strip() or not idempotency_key.strip():
        raise HTTPException(400, "Tenant and idempotency headers are required")
    result = build_ingestion(payload, tenant_id=x_tenant_id, idempotency_key=idempotency_key)
    return result

@router.get("/contracts/{name}/{version}", tags=["contracts"])
async def get_contract(name: str, version: int):
    from nexusforge.domain.contracts import CONTRACTS
    contract = CONTRACTS.get((name, version))
    if contract is None:
        raise HTTPException(404, "Contract not found")
    return contract
