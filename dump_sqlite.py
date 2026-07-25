import sqlite3

conn = sqlite3.connect('mtp_campaigns.db')
try:
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    print("TABLES:", tables)
    
    if ('wallet_transactions',) in tables:
        cursor.execute("SELECT * FROM wallet_transactions ORDER BY created_at DESC LIMIT 10")
        print("\n--- SQLITE TRANSACTIONS ---")
        for row in cursor.fetchall():
            print(row)
            
    if ('user_wallets',) in tables:
        cursor.execute("SELECT * FROM user_wallets")
        print("\n--- SQLITE WALLETS ---")
        for row in cursor.fetchall():
            print(row)
finally:
    conn.close()
