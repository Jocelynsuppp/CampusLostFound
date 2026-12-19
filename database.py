from supabase import create_client

SUPABASE_URL= "https://vtnlwtyjstwthwkctdll.supabase.co"
SUPABASE_KEY= "sb_publishable_l6lAaO0jKBss3bxJrEfp2A_lyO0naF-"


def connect_database():
    return create_client(SUPABASE_URL, SUPABASE_KEY)


def get_items(supabase):
    return supabase.table("items").select("*").execute().data


def get_matches(supabase):
    return supabase.table("matches").select("*").execute().data