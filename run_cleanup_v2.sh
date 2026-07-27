#!/bin/bash
export SUPABASE_URL=$(gcloud secrets versions access latest --secret="SUPABASE_URL")
export SUPABASE_SERVICE_ROLE_KEY=$(gcloud secrets versions access latest --secret="SUPABASE_SERVICE_ROLE_KEY")
export DATABASE_URL=$(gcloud secrets versions access latest --secret="naijaboost-prod-db-url")

cat << 'PYEOF' > actual_cleanup_v2.py
import os
import sys
from supabase import create_client, Client
import psycopg2

supabase_url = os.environ.get("SUPABASE_URL")
supabase_key = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")
db_url = os.environ.get("DATABASE_URL")

if not supabase_url or not supabase_key:
    print("Supabase credentials missing.")
    sys.exit(1)

supabase_admin: Client = create_client(supabase_url, supabase_key)

print("Fetching all users from Supabase Auth...")
try:
    response = supabase_admin.auth.admin.list_users()
    if isinstance(response, list):
        users = response
    elif hasattr(response, 'users'):
        users = response.users
    else:
        users = response.get('users', [])
except Exception as e:
    print(f"Error fetching users: {e}")
    sys.exit(1)

supabase_deleted_count = 0
for user in users:
    uid = user.id if hasattr(user, 'id') else user.get('id')
    email = user.email if hasattr(user, 'email') else user.get('email', 'unknown')
    print(f"Deleting user {uid} ({email})...")
    try:
        supabase_admin.auth.admin.delete_user(uid)
        supabase_deleted_count += 1
    except Exception as e:
        print(f"Failed to delete {uid}: {e}")

print(f"Successfully deleted {supabase_deleted_count} users from Supabase Auth.")

print("\nConnecting to local PostgreSQL database...")
try:
    conn = psycopg2.connect(db_url)
    with conn.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM user_wallets;")
        wallet_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM users;")
        user_count = cursor.fetchone()[0]

        if wallet_count > 0:
            cursor.execute("DELETE FROM user_wallets;")
        
        if user_count > 0:
            cursor.execute("DELETE FROM users;")

        conn.commit()

        print(f"Deleted {wallet_count} wallet records from local DB.")
        print(f"Deleted {user_count} user records from local DB.")
    conn.close()
except Exception as e:
    print(f"Failed to delete records from local PostgreSQL database: {e}")
    sys.exit(1)

print("\nCleanup Complete.")
PYEOF

.venv/bin/python actual_cleanup_v2.py
