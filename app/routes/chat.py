from fastapi import APIRouter, HTTPException, Depends

from service.chat import qwen_chat, deepseek_chat
from model.chat import ChatRequest
from service.usage import increment_usage
from service.user import get_user_profile
from service.usage import get_usage_from_db

router = APIRouter()

@router.post("/qwen")
async def qwen(req: ChatRequest, profile=Depends(get_user_profile)):
    # 1️⃣ Validate input
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    usage = get_usage_from_db(profile["id"])

    if usage["usage_count"] > 10 and not profile["is_paid"]:
        raise HTTPException(status_code=429, detail="Usage limit reached")

    try:
        # 4️⃣ Call OpenAI safely
        response = await qwen_chat(req.message)

        # 5️⃣ Track usage (tokens or requests)
        increment_usage(profile["id"], response["tokens"])

        return {"reply": response["content"]}

    except Exception as e:
        raise HTTPException(status_code=500, detail="AI service error")
    

@router.post("/deepseek")
async def deepseek(req: ChatRequest, profile=Depends(get_user_profile)):
    # 1️⃣ Validate input
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    usage = get_usage_from_db(profile["id"])

    # 3️⃣ (IMPORTANT) usage limit
    if usage["usage_count"] > 10 and not profile["is_paid"]:
        raise HTTPException(status_code=429, detail="Usage limit reached")

    try:
        # 4️⃣ Call OpenAI safely
        response = await deepseek_chat(req.message)

        # 5️⃣ Track usage (tokens or requests)
        increment_usage(profile["id"], response["tokens"])

        return {"reply": response["content"]}

    except Exception as e:
        raise HTTPException(status_code=500, detail="AI service error")