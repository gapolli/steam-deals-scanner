import os
import sys
from src.database import upload_deals_to_supabase

def run_live_database_check():
    print("Initializing live Supabase connectivity check...")
    
    supabase_url = os.environ.get("SUPABASE_URL")
    supabase_key = os.environ.get("SUPABASE_KEY")
    
    if not supabase_url or not supabase_key:
        print("ERROR: Environmental variables 'SUPABASE_URL' or 'SUPABASE_KEY' are missing.")
        sys.exit(1)
        
    print(f"Targeting cloud URL endpoint: {supabase_url}")
    
    mock_deal = [{
        "app_id": 999999,
        "name": "Database Connectivity Connection Test Game",
        "discount_percent": 99,
        "original_price": 100.00,
        "final_price": 1.00,
        "url": "https://steampowered.com",
        "is_mega_deal": True
    }]
    
    success = upload_deals_to_supabase(
        deals=mock_deal,
        supabase_url=supabase_url,
        supabase_key=supabase_key
    )
    
    if success:
        print("\nSUCCESS: Connection confirmed! Rows transmitted and inserted into Supabase safely.")
        sys.exit(0)
    else:
        print("\nFAILURE: Communication with Supabase dropped or tables reject parameters.")
        sys.exit(1)

if __name__ == "__main__":
    run_live_database_check()