import os
import sys
from dotenv import load_dotenv

load_dotenv()

def cleanup():
    from services.supabase_client import supabase_admin, is_supabase_configured
    from main import get_db_url
    import psycopg2

    print("Checking Supabase connection...")
    if not is_supabase_configured() or not supabase_admin:
        print("Supabase is not configured or admin client is missing.")
        sys.exit(1)

    print("Fetching all users from Supabase Auth...")
    try:
        response = supabase_admin.auth.admin.list_users()
        users = response.users if hasattr(response, 'users') else response.get('users', [])
    except Exception as e:
        print(f"Error fetching users: {e}")
        # Try pagination if list_users() returns a different format
        try:
            users = []
            page = 1
            while True:
                res = supabase_admin.auth.admin.list_users(page=page, per_page=100)
                if not res.users:
                    break
                users.extend(res.users)
                page += 1
        except Exception as e2:
            print(f"Error fetching users with pagination: {e2}")
            sys.exit(1)

    print(f"Found {len(users)} users in Supabase Auth.")
    supabase_deleted_count = 0

    for user in users:
        uid = user.id
        print(f"Deleting user {uid} ({user.email})...")
        try:
            supabase_admin.auth.admin.delete_user(uid)
            supabase_deleted_count += 1
        except Exception as e:
            print(f"Failed to delete {uid}: {e}")

    print(f"Successfully deleted {supabase_deleted_count} users from Supabase Auth.")

    print("\nConnecting to local PostgreSQL database...")
    db_url = get_db_url()
    try:
        conn = psycopg2.connect(db_url)
        with conn.cursor() as cursor:
            # Check how many wallets exist
            cursor.execute("SELECT COUNT(*) FROM user_wallets;")
            wallet_count = cursor.fetchone()[0]

            # Check how many users exist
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

if __name__ == '__main__':
    cleanup()
