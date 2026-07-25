import psycopg2
import os

db_url = "postgresql://test_user:test_password@localhost:5433/test_db"
conn = psycopg2.connect(db_url)
try:
    with conn.cursor() as cursor:
        cursor.execute("SELECT user_id, amount_ngn, transaction_id, created_at FROM wallet_transactions ORDER BY created_at DESC LIMIT 10")
        rows = cursor.fetchall()
        print("--- RECENT TRANSACTIONS ---")
        for row in rows:
            print(row)
        
        cursor.execute("SELECT user_id, balance_ngn FROM user_wallets")
        rows = cursor.fetchall()
        print("\n--- ALL WALLETS ---")
        for row in rows:
            print(row)
finally:
    conn.close()
