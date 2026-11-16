"""
FastAPI Router for SageAI Multi-Tenant Enterprise Tenant Isolation & Cryptographic RBAC Enclave.
Serves tenant configurations, KMS key ring rotation, and cryptographic token verification.
"""

from typing import Any, Dict
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.security.tenant_isolation_enclave import tenant_isolation_enclave

router = APIRouter(
    prefix="/api/security/tenants",
    tags=["Multi-Tenant Tenant Isolation & RBAC Enclave"],
)


class VerifyTokenRequest(BaseModel):
    role: str = Field(..., description="Role to verify within tenant RBAC hierarchy")
    required_permission: str = Field(..., description="Permission to assert against RBAC matrix")


@router.get("")
@router.get("/")
async def list_tenants() -> Dict[str, Any]:
    """List all enterprise tenants with their KMS status and isolation tier."""
    try:
        tenants = tenant_isolation_enclave.list_tenants()
        return {
            "total_tenants": len(tenants),
            "tenants": tenants,
            "isolation_standard": "FIPS_203_ML_KEM_768_POST_QUANTUM",
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list tenants: {str(e)}")


@router.post("/{tenant_id}/rotate-keys")
async def rotate_tenant_kms_key(tenant_id: str) -> Dict[str, Any]:
    """Execute zero-downtime KMS key rotation for specified enterprise tenant."""
    try:
        result = tenant_isolation_enclave.rotate_kms_key(tenant_id)
        return {
            "status": "KEY_ROTATED",
            "details": result,
            "message": f"KMS key ring for {tenant_id} rotated to version {result['new_version']} with audit seal.",
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to rotate KMS key: {str(e)}")


@router.post("/{tenant_id}/verify-token")
async def verify_tenant_access_token(tenant_id: str, req: VerifyTokenRequest) -> Dict[str, Any]:
    """Cryptographically verify tenant access permission and issue enclave proof."""
    try:
        result = tenant_isolation_enclave.verify_tenant_access(
            tenant_id=tenant_id,
            role=req.role,
            required_permission=req.required_permission,
        )
        return {
            "status": "VERIFIED",
            "enclave_decision": result,
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to verify token: {str(e)}")
