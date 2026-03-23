from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import jwt
import httpx
import json
from service.config import SUPABASE_JWKS_URL, ALGORITHM, SUPABASE_KEY
from service.config import supabase

security = HTTPBearer()
jwks_cache = None

async def get_user_from_db(user_id: str):
    res = await supabase.table("profiles").select("*").eq("id", user_id).single().execute()
    return res.data

async def get_jwks():
    global jwks_cache
    if jwks_cache:
        return jwks_cache
    
    headers = {"apikey": SUPABASE_KEY}
    async with httpx.AsyncClient() as client:
      res = await client.get(SUPABASE_JWKS_URL, headers=headers)
      data = res.json()
      if "keys" not in data:
          raise Exception(f"Invalid JWKS response: {data}")
      jwks_cache = data
    return jwks_cache


def get_rsa_key(token, jwks):
    headers = jwt.get_unverified_header(token)
    kid = headers.get("kid")

    for key in jwks["keys"]:
        if key["kid"] == kid:
            # Convert JWK dict to PEM
            return jwt.RSAAlgorithm.from_jwk(json.dumps(key))

    raise HTTPException(status_code=401, detail="Invalid token")

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
):
    if not credentials:
        raise HTTPException(401, "No API key found in request")
    
    token = credentials.credentials

    try:
        jwks = await get_jwks()
        key = get_rsa_key(token, jwks)

        payload = jwt.decode(
            token,
            key,
            algorithms=[ALGORITHM],
            audience="authenticated",
        )

        user_id = payload.get("sub")

        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid token")

        user = await get_user_from_db(user_id)

        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        return user

    except Exception as e:
        print("JWT ERROR:", str(e))
        raise HTTPException(status_code=401, detail="Invalid or expired token")