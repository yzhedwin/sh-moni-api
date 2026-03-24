from config.supabase import supabase
from fastapi import HTTPException
from datetime import date

def increment_usage(user_id: str, token_count: int):
    try:
        supabase.rpc("increment_usage", {"uid": user_id}).execute()
    except Exception as e:
            print(e)
    try:
        supabase.rpc("increment_token_count", {"token_used": token_count}).execute()
    except Exception as e:
            print(e)

def get_usage_from_db(user_id: str):
  today = date.today().isoformat()
  res = supabase.table("user_usages").select("*").eq("id", user_id).eq("date", today).single().execute()
  if not res.data:
      raise HTTPException(status_code=404, detail="User usage record not found")
  return res.data
