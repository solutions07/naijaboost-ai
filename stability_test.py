import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_URL = os.environ.get("DATABASE_URL", "postgresql://test_user:test_password@localhost:5433/test_db")
USER_ID = "ceo_solutions007"

def init_test_db():
    conn = psycopg2.connect(DB_URL)
    conn.autocommit = True
    try:
        with conn.cursor() as cur:
            # Create user_wallets table if not exists for the test
            cur.execute("""
                CREATE TABLE IF NOT EXISTS user_wallets (
                    id SERIAL PRIMARY KEY,
                    user_id VARCHAR(255) UNIQUE NOT NULL,
                    balance_ngn NUMERIC(10, 2) DEFAULT 0.00,
                    balance_usd NUMERIC(10, 4) DEFAULT 0.0000,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            # Create transactions table
            cur.execute("""
                CREATE TABLE IF NOT EXISTS wallet_transactions (
                    id SERIAL PRIMARY KEY,
                    transaction_id VARCHAR(255) UNIQUE NOT NULL,
                    user_id VARCHAR(255) NOT NULL,
                    amount_ngn NUMERIC(10, 2) NOT NULL,
                    amount_usd NUMERIC(10, 4) NOT NULL,
                    exchange_rate NUMERIC(10, 2),
                    gateway VARCHAR(50),
                    type VARCHAR(50),
                    status VARCHAR(50),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            print("[+] Database schema initialized.")
    finally:
        conn.close()

def run_test():
    print(f"Connecting to database at {DB_URL}")
    conn = psycopg2.connect(DB_URL)
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT balance_ngn FROM user_wallets WHERE user_id = %s", (USER_ID,))
            row = cur.fetchone()
            current_balance = float(row[0]) if row else 0.0
            print(f"[*] Current Balance for {USER_ID}: {current_balance} NGN")

            # Update balance by 5000 NGN
            new_balance = current_balance + 5000.0
            
            if row:
                cur.execute("UPDATE user_wallets SET balance_ngn = %s WHERE user_id = %s", (new_balance, USER_ID))
            else:
                cur.execute("INSERT INTO user_wallets (user_id, balance_ngn, balance_usd) VALUES (%s, %s, %s)", (USER_ID, new_balance, new_balance/1600.0))
            conn.commit()

            print(f"[+] Successfully wrote new balance: {new_balance} NGN to database.")
    except Exception as e:
        print(f"[-] Database Error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    init_test_db()
    run_test()
