import os
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
SUPABASE_JWKS_URL = f"{SUPABASE_URL}/auth/v1/keys"
ALGORITHM = "RS256"


supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
