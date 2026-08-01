import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('quantum_bank.db')
    cursor = conn.cursor()
    
    # Main Users Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            account_no INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            password TEXT NOT NULL,
            wallet_balance REAL DEFAULT 1000.0,
            sbi_balance REAL DEFAULT 5000.0,
            hdfc_balance REAL DEFAULT 12000.0,
            mf_investment REAL DEFAULT 0.0
        )
    ''')
    
    # Transactions Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            account_no INTEGER,
            type TEXT,
            amount REAL,
            date TEXT
        )
    ''')
    conn.commit()
    conn.close()

def create_account(name, password):
    conn = sqlite3.connect('quantum_bank.db')
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO users (name, password, wallet_balance, sbi_balance, hdfc_balance, mf_investment) 
        VALUES (?, ?, 1000.0, 5000.0, 12000.0, 0.0)
    ''', (name, password))
    account_no = cursor.lastrowid
    conn.commit()
    conn.close()
    return account_no

def login_user(account_no, password):
    conn = sqlite3.connect('quantum_bank.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE account_no = ? AND password = ?', (account_no, password))
    user = cursor.fetchone()
    conn.close()
    return user

def get_user_data(account_no):
    conn = sqlite3.connect('quantum_bank.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE account_no = ?', (account_no,))
    user = cursor.fetchone()
    conn.close()
    return user

def update_balances(account_no, wallet, sbi, hdfc, mf):
    conn = sqlite3.connect('quantum_bank.db')
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE users SET wallet_balance = ?, sbi_balance = ?, hdfc_balance = ?, mf_investment = ?
        WHERE account_no = ?
    ''', (wallet, sbi, hdfc, mf, account_no))
    conn.commit()
    conn.close()

def log_transaction(account_no, t_type, amount):
    conn = sqlite3.connect('quantum_bank.db')
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute('INSERT INTO transactions (account_no, type, amount, date) VALUES (?, ?, ?, ?)',
                   (account_no, t_type, amount, now))
    conn.commit()
    conn.close()

def get_transactions(account_no):
    conn = sqlite3.connect('quantum_bank.db')
    cursor = conn.cursor()
    cursor.execute('SELECT type, amount, date FROM transactions WHERE account_no = ? ORDER BY id DESC', (account_no,))
    rows = cursor.fetchall()
    conn.close()
    return rows