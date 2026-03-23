from fastapi import APIRouter, HTTPException, Depends

from service.chat import qwen_chat, deepseek_chat
from model.chat import ChatRequest
from service.usage import increment_usage
from service.user import get_current_user

router = APIRouter()

@router.post("/qwen")
async def qwen(req: ChatRequest, user=Depends(get_current_user)):
    # 1️⃣ Validate input
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    # 2️⃣ Check subscription
    if not user.is_paid:
        raise HTTPException(status_code=403, detail="Upgrade required")

    # 3️⃣ (IMPORTANT) usage limit
    if user.usage_count > 1:
        raise HTTPException(status_code=429, detail="Usage limit reached")

    try:
        # 4️⃣ Call OpenAI safely
        response = await qwen_chat(req.message)

        # 5️⃣ Track usage (tokens or requests)
        await increment_usage(user.id)

        return {"reply": response}

    except Exception as e:
        raise HTTPException(status_code=500, detail="AI service error")
    

@router.post("/deepseek")
async def deepseek(req: ChatRequest, user=Depends(get_current_user)):
    # 1️⃣ Validate input
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    # 2️⃣ Check subscription
    if not user.is_paid:
        raise HTTPException(status_code=403, detail="Upgrade required")

    # 3️⃣ (IMPORTANT) usage limit
    if user.usage_count > 1:
        raise HTTPException(status_code=429, detail="Usage limit reached")

    try:
        # 4️⃣ Call OpenAI safely
        response = await deepseek_chat(req.message)

        # 5️⃣ Track usage (tokens or requests)
        await increment_usage(user.id)

        return {"reply": response}

    except Exception as e:
        raise HTTPException(status_code=500, detail="AI service error")