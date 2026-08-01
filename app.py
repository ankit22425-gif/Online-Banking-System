import streamlit as st
import pandas as pd
import database as db

# Page Config with Dark Theme Feel
st.set_page_config(page_title="Quantum Finance", page_icon="⚡", layout="wide")
db.init_db()

# --- ULTRA NEON DARK CSS DESIGN ---
st.markdown("""
    <style>
    .stApp {
        background-color: #05070a;
        color: #e0e6ed;
    }
    h1, h2, h3 {
        color: #00f2ff !important;
        font-family: 'Space Grotesk', sans-serif;
    }
    .stButton>button {
        background: linear-gradient(90deg, #00f2ff, #0088ff);
        color: black !important;
        border-radius: 10px;
        border: none;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton>button:hover {
        box-shadow: 0px 0px 15px #00f2ff;
        transform: scale(1.02);
    }
    .bank-card {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(0, 242, 255, 0.2);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.5);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center;'>⚡ QUANTUM FINANCE</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94a3b8;'>Next-Gen Decentralized Super App Prototype</p>", unsafe_allow_html=True)
st.markdown("---")

# Navigation Sidebar
st.sidebar.markdown("<h2 style='color: #00f2ff;'>🌐 Menu</h2>", unsafe_allow_html=True)
menu = ["🔒 Secure Login", "📝 Create Quantum ID"]
choice = st.sidebar.selectbox("Action", menu)

# --- ACCOUNT CREATION ---
if choice == "📝 Create Quantum ID":
    st.subheader("Generate New Quantum Financial Node")
    name = st.text_input("👤 Enter Your Name")
    password = st.text_input("🔑 Choose Security Pin/Password", type='password')
    
    if st.button("🚀 Initialize Node"):
        if name and password:
            acc_no = db.create_account(name, password)
            st.balloons()
            st.success(f"🎉 Quantum ID Activated! Your Account Number is: {acc_no}")
        else:
            st.error("Please fill all details.")

# --- LOGIN & ADVANCED DASHBOARD ---
elif choice == "🔒 Secure Login":
    if 'logged_in' not in st.session_state:
        st.session_state['logged_in'] = False
        st.session_state['acc'] = None

    if not st.session_state['logged_in']:
        st.subheader("Identity Authentication")
        acc_no = st.text_input("💳 Quantum Account Number")
        password = st.text_input("🔑 Security Password", type='password')
        
        if st.button("🔓 Authenticate"):
            user = db.login_user(acc_no, password)
            if user:
                st.session_state['logged_in'] = True
                st.session_state['acc'] = acc_no
                st.rerun()
            else:
                st.error("Invalid Credentials.")
    else:
        # User is logged in, fetch live data
        user_data = db.get_user_data(st.session_state['acc'])
        wallet, sbi, hdfc, mf = user_data[3], user_data[4], user_data[5], user_data[6]
        
        st.markdown(f"### 👋 Node Active: *{user_data[1]}* (Acc No: {st.session_state['acc']})")
        
        if st.sidebar.button("🚪 De-authenticate / Logout"):
            st.session_state['logged_in'] = False
            st.rerun()
            
        st.markdown("---")
        
        # --- FEATURE 1: ALL BANK ACCOUNTS SHOW (REAL LIFE LOOK) ---
        st.markdown("### 🏦 Your Unified Bank Accounts")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"<div class='bank-card'><h4 style='color:#00f2ff;'>📱 App Wallet</h4><h2>₹{wallet}</h2></div>", unsafe_allow_html=True)
        with col2:
            st.markdown(f"<div class='bank-card'><h4 style='color:#ff9900;'>🦁 State Bank of India</h4><h2>₹{sbi}</h2></div>", unsafe_allow_html=True)
        with col3:
            st.markdown(f"<div class='bank-card'><h4 style='color:#0066cc;'>🔷 HDFC Bank</h4><h2>₹{hdfc}</h2></div>", unsafe_allow_html=True)
        with col4:
            st.markdown(f"<div class='bank-card'><h4 style='color:#22c55e;'>📈 Mutual Funds</h4><h2>₹{mf}</h2></div>", unsafe_allow_html=True)

        st.markdown("<br><br>", unsafe_allow_html=True)
        
        # Dashboard Tabs for Advanced Features
        tab1, tab2, tab3 = st.tabs(["📊 Mutual Funds Investment", "🔌 Bill Payments & Utilities", "📜 Ledger History"])
        
        # --- ADVANCED FEATURE 2: MUTUAL FUNDS ---
        with tab1:
            st.subheader("📈 Quantum Wealth Management")
            st.write("Invest surplus cash directly from your Linked Bank Accounts into high-yield mutual funds.")
            
            fund_source = st.selectbox("Select Funding Source", ["State Bank of India", "HDFC Bank"])
            invest_amount = st.number_input("Enter Amount to Invest (₹)", min_value=100.0, step=500.0)
            
            if st.button("⚡ Confirm SIP / Investment"):
                if fund_source == "State Bank of India" and sbi >= invest_amount:
                    sbi -= invest_amount
                    mf += invest_amount
                    db.update_balances(st.session_state['acc'], wallet, sbi, hdfc, mf)
                    db.log_transaction(st.session_state['acc'], f"Invested in MF via SBI", invest_amount)
                    st.toast("Investment Successful!", icon="✅")
                    st.rerun()
                elif fund_source == "HDFC Bank" and hdfc >= invest_amount:
                    hdfc -= invest_amount
                    mf += invest_amount
                    db.update_balances(st.session_state['acc'], wallet, sbi, hdfc, mf)
                    db.log_transaction(st.session_state['acc'], f"Invested in MF via HDFC", invest_amount)
                    st.toast("Investment Successful!", icon="✅")
                    st.rerun()
                else:
                    st.error("Selected Bank Account has insufficient funds.")

        # --- ADVANCED FEATURE 3: BILL PAYMENTS ---
        with tab2:
            st.subheader("🔌 Instant Utility Bill Pay")
            bill_type = st.selectbox("Select Utility", ["⚡ Electricity Bill", "📱 Mobile Postpaid", "✈️ Travel Ticket Booking"])
            bill_amount = st.number_input("Bill / Ticket Amount (₹)", min_value=10.0, max_value=5000.0, step=50.0)
            
            if st.button("💳 Pay via App Wallet"):
                if wallet >= bill_amount:
                    wallet -= bill_amount
                    db.update_balances(st.session_state['acc'], wallet, sbi, hdfc, mf)
                    db.log_transaction(st.session_state['acc'], f"Paid for {bill_type}", bill_amount)
                    st.success(f"🎉 Payment of ₹{bill_amount} for {bill_type} successfully processed!")
                    st.rerun()
                else:
                    st.error("Insufficient Wallet Balance. Please load money or use linked banks.")

        # --- LEDGER & TRANSACTION HISTORY ---
        with tab3:
            st.subheader("📜 Quantum Ledger Transaction History")
            history = db.get_transactions(st.session_state['acc'])
            if history:
                df = pd.DataFrame(history, columns=["Transaction Details", "Amount (₹)", "Timestamp"])
                st.dataframe(df, use_container_width=True)
                
                st.markdown("#### 📊 Real-time Expense Chart")
                st.line_chart(df.set_index("Timestamp")["Amount (₹)"])
            else:
                st.info("No transaction telemetry available yet.")
            
