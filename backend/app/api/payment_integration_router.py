from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.db.database import get_db
from app.db.models import Application, FeePayment
from app.schemas.all_schemas import FeePaymentCreate
from app.core.security import require_student

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/initiate")
async def initiate_payment(
    application_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_student)
):
    """
    Simulates sending a request to the external Payment Module.
    Returns a mock payment gateway URL.
    """
    result = await db.execute(select(Application).where(Application.id == application_id))
    application = result.scalars().first()
    
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
        
    if application.status != "Fee Pending":
        raise HTTPException(status_code=400, detail="Application not in Fee Pending state")

    # Mock external call logic here
    payment_gateway_url = f"https://mock-payment-gateway.erp.local/pay?app_id={application_id}&amount=150000"
    
    return {"payment_url": payment_gateway_url}

@router.post("/webhook")
async def payment_webhook(
    payment_data: FeePaymentCreate,
    db: AsyncSession = Depends(get_db)
):
    """
    Webhook endpoint to receive status from external Payment Module.
    Does not require user token, usually secured by server-to-server HMAC.
    """
    result = await db.execute(select(Application).where(Application.id == payment_data.application_id))
    application = result.scalars().first()
    
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")

    payment = FeePayment(**payment_data.model_dump())
    db.add(payment)
    
    if payment_data.status == "Success":
        application.status = "Fee Paid"
    
    await db.commit()
    return {"status": "Payment recorded"}
