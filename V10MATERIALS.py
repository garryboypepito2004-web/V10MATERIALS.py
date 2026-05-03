import os
import subprocess
import sys

# --- AUTO-INSTALL MISSING LIBRARIES ---
try:
    import pytz
except ImportError:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pytz"])
    import pytz

import streamlit as st
import smtplib
import pandas as pd
from datetime import datetime
from email.message import EmailMessage

# ═════════════════ SYSTEM SETTINGS ═════════════════
SENDER_EMAIL = "garryboypepito71@gmail.com"
SENDER_PASSWORD = "fhyv cimp gync wjmj" 
PH_TIMEZONE = pytz.timezone('Asia/Manila')
DB_FILE = "inventory_data.csv" 
# ══════════════════════════════════════════════════

st.set_page_config(page_title="AILYN PRO V10.2 GOLD", layout="centered")

# --- PERMANENT DATABASE LOGIC ---
def load_data():
    if os.path.exists(DB_FILE):
        df = pd.read_csv(DB_FILE)
        # Ensure QTY exists for the new image-style layout
        if "QTY" not in df.columns: df["QTY"] = 1
        return df
    return pd.DataFrame(columns=["Date", "Category", "Description", "QTY", "Price", "Total"])

def save_to_db(category, description, qty, price, total):
    now_ph = datetime.now(PH_TIMEZONE)
    new_entry = pd.DataFrame([{
        "Date": now_ph.strftime('%Y-%m-%d'),
        "Category": category,
        "Description": description,
        "QTY": qty,
        "Price": price,
        "Total": total
    }])
    df = load_data()
    df = pd.concat([df, new_entry], ignore_index=True)
    df.to_csv(DB_FILE, index=False)

# --- IMAGE-MATCHED EMAIL RECEIPT STRUCTURE ---
def build_image_style_report(df_records, spent, allocation, balance):
    now_ph = datetime.now(PH_TIMEZONE)
    date_str = now_ph.strftime('%Y-%m-%d')
    time_str = now_ph.strftime('%I:%M %p')
    
    rows = ""
    for _, r in df_records.iterrows():
        rows += f"""
        <tr style="border-bottom: 1px solid #eee;">
            <td style="padding: 15px 5px; font-size: 13px;">{r['Date']}</td>
            <td style="padding: 15px 5px; font-size: 13px; text-align: center;">{r['QTY']}</td>
            <td style="padding: 15px 5px; font-size: 13px; font-weight: bold; color: #1a5d2a;">{r['Description']}</td>
            <td style="padding: 15px 5px; font-size: 13px; text-align: right;">{r.get('Price', 0.0):,.2f}</td>
            <td style="padding: 15px 5px; font-size: 13px; text-align: right; font-weight: bold;">{r['Total']:,.2f}</td>
        </tr>
        """
    
    return f"""
    <div style="background-color: #f4f4f4; padding: 20px; font-family: 'Helvetica', Arial, sans-serif; color: #333;">
        <div style="max-width: 700px; margin: auto; background: white; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 10px rgba(0,0,0,0.1);">
            
            <!-- HEADER SECTION -->
            <div style="background-color: #1a5d2a; color: white; padding: 30px; text-align: center;">
                <h1 style="margin: 0; font-size: 28px; letter-spacing: 2px;">AILYN CONSTRUCTION</h1>
                <p style="margin: 5px 0; font-size: 12px; opacity: 0.8;">OFFICIAL INVENTORY SYSTEM</p>
                <p style="margin: 15px 0 0; font-size: 11px;">{date_str} | {time_str}</p>
            </div>

            <div style="padding: 20px;">
                <p style="font-size: 14px; font-weight: bold; color: #1a5d2a; margin-bottom: 15px;">GOOD DAY TAYLIN,</p>
                <p style="font-size: 12px; color: #666; margin-bottom: 20px;">Below is the updated material inventory and financial tracking for our current residential project.</p>

                <!-- BUDGET SUMMARY -->
                <div style="background: #f0f0f0; padding: 10px; font-size: 10px; font-weight: bold; color: #1a5d2a; margin-bottom: 10px;">BUDGET SUMMARY</div>
                <div style="display: flex; justify-content: space-between; font-size: 13px; margin-bottom: 25px; padding: 0 5px;">
                    <span>INITIAL PROJECT ALLOCATION</span>
                    <span style="font-weight: bold;">PHP {allocation:,.2f}</span>
                </div>

                <!-- TABLE SECTION -->
                <div style="background: #f0f0f0; padding: 10px; font-size: 10px; font-weight: bold; color: #1a5d2a; margin-bottom: 5px;">MATERIAL & EXPENSES</div>
                <table style="width: 100%; border-collapse: collapse; margin-bottom: 30px;">
                    <thead>
                        <tr style="font-size: 10px; color: #888; text-align: left; border-bottom: 2px solid #eee;">
                            <th style="padding: 10px 5px;">DATE</th>
                            <th style="padding: 10px 5px; text-align: center;">QTY</th>
                            <th style="padding: 10px 5px;">DESCRIPTION</th>
                            <th style="padding: 10px 5px; text-align: right;">PRICE</th>
                            <th style="padding: 10px 5px; text-align: right;">TOTAL</th>
                        </tr>
                    </thead>
                    <tbody>{rows}</tbody>
                </table>

                <!-- FINAL BALANCE CARD -->
                <div style="background: #1a5d2a; color: white; padding: 25px; border-radius: 15px; margin-bottom: 40px;">
                    <p style="margin: 0; font-size: 12px;">TOTAL SPENT: PHP {spent:,.2f}</p>
                    <p style="margin: 5px 0 0; font-size: 12px;">ALLOCATION: PHP {allocation:,.2f}</p>
                    <div style="border-top: 1px dashed rgba(255,255,255,0.3); margin: 15px 0;"></div>
                    <p style="margin: 0; font-size: 12px; font-weight: bold;">FINAL BALANCE (LEFTOVER)</p>
                    <h1 style="margin: 5px 0 0; font-size: 32px;">PHP {balance:,.2f}</h1>
                </div>

                <div style="text-align: center; font-size: 11px; color: #1a5d2a; font-weight: bold;">
                    THANK YOU FOR YOUR TIME TO SEE THIS EMAIL TAYLIN LOVE HEART ❤️
                    <p style="color: #888; font-weight: normal; margin-top: 5px;">Garry Boy Pepito</p>
                </div>
            </div>
        </div>
    </div>
    """

# --- UI STYLING: TITANIUM EMERALD ---
st.markdown("""
    <style>
    .stApp { background: #0a1914; color: white; }
    [data-testid="stVerticalBlock"] > div > [data-testid="stVerticalBlock"] { 
        background: rgba(255, 255, 255, 0.05) !important; backdrop-filter: blur(40px);
        border-radius: 40px; padding: 50px; border: 1px solid rgba(52, 211, 153, 0.2);
    }
    .hero-box {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.1), rgba(6, 78, 59, 0.2));
        border: 1px solid rgba(52, 211, 153, 0.4); border-radius: 35px; 
        padding: 45px 20px; text-align: center; margin-bottom: 30px;
    }
    .stButton>button { background: rgba(52, 211, 153, 0.05); color: #34d399; border: 1px solid #34d399; height: 60px; border-radius: 20px; font-weight: 900; width: 100%; }
    </style>
    """, unsafe_allow_html=True)

# --- CORE APP LOGIC ---
if 'mode' not in st.session_state: st.session_state.mode = "menu"
if 'budget' not in st.session_state: st.session_state.budget = 0.0

df_records = load_data()
spent = df_records['Total'].sum()
balance = st.session_state.budget - spent

st.markdown(f"""
    <div class="hero-box">
        <div style="color: #10b981; font-size: 12px; letter-spacing: 5px; font-weight:700;">AILYN CONSTRUCTION V10.2</div>
        <div style="font-size: 64px; font-weight: 900;">₱ {balance:,.2f}</div>
        <div style="color: rgba(255,255,255,0.4); font-size: 10px;">PH TIME: {datetime.now(PH_TIMEZONE).strftime('%I:%M %p')}</div>
    </div>
""", unsafe_allow_html=True)

if st.session_state.mode == "menu":
    c1, c2, c3 = st.columns(3); c4, c5, c6 = st.columns(3)
    if c1.button("➕ ADD ITEM"): st.session_state.mode = "MAT"; st.rerun()
    if c2.button("🚚 DELIVERY"): st.session_state.mode = "DEL"; st.rerun()
    if c3.button("📦 OTHERS"): st.session_state.mode = "OTH"; st.rerun()
    if c4.button("💰 SET FUND"): st.session_state.mode = "FUND"; st.rerun()
    if c5.button("🔄 REFRESH"): st.rerun()
    if c6.button("🗑️ WIPE DATA"): 
        if os.path.exists(DB_FILE): os.remove(DB_FILE); st.rerun()

    if not df_records.empty:
        st.dataframe(df_records.iloc[::-1], use_container_width=True)
        report_html = build_image_style_report(df_records, spent, st.session_state.budget, balance)
        
        st.markdown("---")
        col_send, col_dl = st.columns(2)
        with col_send:
            if st.button("🚀 DISPATCH GMAIL"):
                try:
                    msg = EmailMessage()
                    msg["Subject"] = f"Ailyn Construction Report - {datetime.now(PH_TIMEZONE).strftime('%Y-%m-%d')}"
                    msg["From"] = f"AILYN CONSTRUCTION <{SENDER_EMAIL}>"
                    msg["To"] = "garryboypepito2004@gmail.com, ailyn_peps0678@yahoo.com"
                    msg.add_alternative(report_html, subtype="html")
                    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as s:
                        s.login(SENDER_EMAIL, SENDER_PASSWORD)
                        s.send_message(msg)
                    st.success("SENT TO GMAIL & YAHOO")
                except Exception as e: st.error(f"Error: {e}")
        with col_dl:
            st.download_button("💾 DOWNLOAD ONLY", data=report_html, file_name="Ailyn_Receipt.html", mime="text/html")

elif st.session_state.mode == "FUND":
    st.session_state.budget = st.number_input("TOTAL PROJECT FUND", value=st.session_state.budget)
    if st.button("SAVE FUND"): st.session_state.mode = "menu"; st.rerun()

elif st.session_state.mode == "MAT":
    with st.form("m"):
        n = st.text_input("ITEM DESCRIPTION").upper()
        q = st.number_input("QTY", 1)
        p = st.number_input("UNIT PRICE", 0.0)
        if st.form_submit_button("SAVE TO LEDGER"):
            save_to_db("MATERIAL", n, q, p, q*p)
            st.session_state.mode = "menu"; st.rerun()
    if st.button("BACK"): st.session_state.mode = "menu"; st.rerun()