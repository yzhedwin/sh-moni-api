from service.config import supabase


async def increment_usage(user_id: str):
    # 🔹 increment usage_count by 1
    res = supabase.rpc("increment_usage", {"uid": user_id}).execute()
    return res