from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from supabase import Client
from config.supabase import supabase

security = HTTPBearer()
def get_user_from_db(supabase: Client, user_id: str):
  res = supabase.table("profiles").select("*").eq("id", user_id).single().execute()
  if(res is None):
      raise HTTPException(status_code=404, detail="User not found")
  user = res.data
  if not user:
      raise HTTPException(status_code=404, detail="User not found")
  return user

def get_user_profile(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    try:
        user = supabase.auth.get_user(token).user
        if not user:
            raise HTTPException(status_code=401, detail="Invalid token")
        supabase.auth.set_session(token,"")
        profile = get_user_from_db(supabase, user.id)
        return profile
    except Exception as e:
        print(e)
        raise HTTPException(status_code=401, detail=str(e))
    

