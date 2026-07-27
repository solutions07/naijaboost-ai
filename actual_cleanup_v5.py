import psycopg2
import sys

db_url = "postgresql://naijaboost_app:R980Tj7Q0b2NwslBseD3U%2FdY@127.0.0.1:5433/naijaboost_prod"

print("Connecting to local PostgreSQL database...")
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

        print(f"Deleted {wallet_count} wallet records from Cloud SQL DB.")
        print(f"Deleted {user_count} user records from Cloud SQL DB.")
    conn.close()
except Exception as e:
    print(f"Failed to delete records from local PostgreSQL database: {e}")
    sys.exit(1)

print("Cloud SQL Database Cleanup Complete.")
