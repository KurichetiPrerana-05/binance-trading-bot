import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import streamlit as st
import pandas as pd
import requests

# Uncomment these when your bot modules are available:
from bot.client import get_client
from bot.orders import place_order

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="NEXUS · Trading Bot",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ------------------ THEME & STYLES ------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:ital,wght@0,400;0,700;1,400&family=Syne:wght@400;600;700;800&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"] {
    font-family: 'Space Mono', monospace;
    background-color: #080b10 !important;
    color: #c8d6e5 !important;
}

.stApp {
    background: #080b10 !important;
    background-image:
        radial-gradient(ellipse 80% 50% at 50% -20%, rgba(0, 200, 150, 0.07) 0%, transparent 70%),
        repeating-linear-gradient(
            0deg,
            transparent,
            transparent 39px,
            rgba(0, 200, 150, 0.03) 39px,
            rgba(0, 200, 150, 0.03) 40px
        ),
        repeating-linear-gradient(
            90deg,
            transparent,
            transparent 39px,
            rgba(0, 200, 150, 0.03) 39px,
            rgba(0, 200, 150, 0.03) 40px
        );
}

/* ── Header ── */
.nexus-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 28px 8px 20px 8px;
    border-bottom: 1px solid rgba(0, 220, 160, 0.15);
    margin-bottom: 32px;
}
.nexus-logo {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 28px;
    letter-spacing: 4px;
    color: #00e5a0;
    text-shadow: 0 0 30px rgba(0, 229, 160, 0.4);
}
.nexus-logo span {
    color: rgba(0, 229, 160, 0.35);
    font-weight: 400;
}
.nexus-badge {
    font-size: 10px;
    letter-spacing: 3px;
    color: rgba(0, 229, 160, 0.5);
    border: 1px solid rgba(0, 229, 160, 0.2);
    padding: 4px 10px;
    text-transform: uppercase;
}

/* ── Section titles ── */
.section-label {
    font-family: 'Syne', sans-serif;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    color: rgba(0, 229, 160, 0.6);
    text-transform: uppercase;
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    gap: 10px;
}
.section-label::before {
    content: '';
    display: inline-block;
    width: 18px;
    height: 1px;
    background: rgba(0, 229, 160, 0.5);
}

/* ── Cards ── */
.card {
    background: rgba(255, 255, 255, 0.025);
    border: 1px solid rgba(0, 229, 160, 0.1);
    border-radius: 2px;
    padding: 24px;
    margin-bottom: 20px;
    position: relative;
    overflow: hidden;
}
.card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(0, 229, 160, 0.4), transparent);
}

/* ── Price display ── */
.price-display {
    font-family: 'Syne', sans-serif;
    font-size: 42px;
    font-weight: 800;
    color: #00e5a0;
    letter-spacing: -1px;
    line-height: 1;
    margin: 8px 0 4px 0;
    text-shadow: 0 0 40px rgba(0, 229, 160, 0.3);
}
.price-label {
    font-size: 10px;
    letter-spacing: 2px;
    color: rgba(200, 214, 229, 0.4);
    text-transform: uppercase;
}

/* ── Form Inputs ── */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stSelectbox > div > div {
    background: rgba(0, 0, 0, 0.4) !important;
    border: 1px solid rgba(0, 229, 160, 0.15) !important;
    border-radius: 2px !important;
    color: #c8d6e5 !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 13px !important;
}
.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {
    border-color: rgba(0, 229, 160, 0.5) !important;
    box-shadow: 0 0 0 1px rgba(0, 229, 160, 0.2) !important;
}
.stSelectbox > div > div > div {
    color: #c8d6e5 !important;
}

/* ── Labels ── */
label, .stTextInput label, .stNumberInput label, .stSelectbox label {
    font-family: 'Space Mono', monospace !important;
    font-size: 10px !important;
    letter-spacing: 2px !important;
    color: rgba(200, 214, 229, 0.5) !important;
    text-transform: uppercase !important;
}

/* ── Button ── */
.stButton > button {
    width: 100%;
    background: transparent !important;
    color: #00e5a0 !important;
    border: 1px solid rgba(0, 229, 160, 0.5) !important;
    border-radius: 2px !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 11px !important;
    font-weight: 700 !important;
    letter-spacing: 3px !important;
    text-transform: uppercase !important;
    padding: 14px 24px !important;
    transition: all 0.2s ease !important;
    margin-top: 8px;
}
.stButton > button:hover {
    background: rgba(0, 229, 160, 0.08) !important;
    border-color: #00e5a0 !important;
    box-shadow: 0 0 20px rgba(0, 229, 160, 0.15) !important;
}
.stButton > button:active {
    background: rgba(0, 229, 160, 0.15) !important;
}

/* ── BUY / SELL indicator colors ── */
.side-buy { color: #00e5a0; }
.side-sell { color: #ff4d6a; }

/* ── Order History Table ── */
.stDataFrame {
    border: 1px solid rgba(0, 229, 160, 0.1) !important;
}
.stDataFrame table {
    font-family: 'Space Mono', monospace !important;
    font-size: 11px !important;
}
.stDataFrame thead tr th {
    background: rgba(0, 229, 160, 0.05) !important;
    color: rgba(0, 229, 160, 0.7) !important;
    letter-spacing: 1px !important;
    border-bottom: 1px solid rgba(0, 229, 160, 0.15) !important;
}
.stDataFrame tbody tr:hover td {
    background: rgba(0, 229, 160, 0.04) !important;
}

/* ── Metrics ── */
[data-testid="stMetricValue"] {
    font-family: 'Syne', sans-serif !important;
    font-size: 32px !important;
    font-weight: 800 !important;
    color: #00e5a0 !important;
}
[data-testid="stMetricLabel"] {
    font-family: 'Space Mono', monospace !important;
    font-size: 10px !important;
    letter-spacing: 2px !important;
    color: rgba(200, 214, 229, 0.4) !important;
    text-transform: uppercase !important;
}

/* ── Alerts ── */
.stSuccess, .stError, .stWarning, .stInfo {
    border-radius: 2px !important;
    font-family: 'Space Mono', monospace !important;
    font-size: 12px !important;
}
.stSuccess {
    background: rgba(0, 229, 160, 0.07) !important;
    border-left: 3px solid #00e5a0 !important;
}
.stError {
    background: rgba(255, 77, 106, 0.07) !important;
    border-left: 3px solid #ff4d6a !important;
}

/* ── Line chart ── */
[data-testid="stArrowVegaLiteChart"] {
    border: 1px solid rgba(0, 229, 160, 0.08) !important;
    border-radius: 2px !important;
    padding: 8px !important;
    background: rgba(0,0,0,0.2) !important;
}

/* ── Dividers ── */
hr {
    border-color: rgba(0, 229, 160, 0.08) !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: #080b10; }
::-webkit-scrollbar-thumb { background: rgba(0, 229, 160, 0.2); border-radius: 2px; }

/* ── Column gap ── */
[data-testid="column"] { padding: 0 12px !important; }

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 0 !important; padding-bottom: 40px !important; }
</style>

<!-- Header -->
<div class="nexus-header">
    <div class="nexus-logo">NEXUS<span> ·</span> TRADE</div>
    <div class="nexus-badge">● Live</div>
</div>
""", unsafe_allow_html=True)


# ------------------ LAYOUT ------------------
col1, col2 = st.columns([1, 2], gap="large")


# ------------------ LEFT: ORDER FORM ------------------
with col1:
    st.markdown('<div class="section-label">Order Execution</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)

    symbol = st.text_input("Symbol", "BTCUSDT")
    side = st.selectbox("Side", ["BUY", "SELL"])
    order_type = st.selectbox("Order Type", ["MARKET", "LIMIT", "STOP_LIMIT"])
    quantity = st.number_input("Quantity", value=0.001, format="%.4f")

    price = None
    stop_price = None
    if order_type in ["LIMIT", "STOP_LIMIT"]:
        price = st.number_input("Limit Price (USDT)", value=70000.0, format="%.2f")
    if order_type == "STOP_LIMIT":
        stop_price = st.number_input("Stop Price (USDT)", value=70500.0, format="%.2f")

    st.markdown("</div>", unsafe_allow_html=True)

    if st.button(f"{'▲ EXECUTE BUY' if side == 'BUY' else '▼ EXECUTE SELL'}"):
        try:
            # Uncomment when bot modules are ready:
            # client = get_client()
            # order = place_order(client, symbol, side, order_type, quantity, price, stop_price)
            order = {
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "qty": quantity,
                "price": price or "MARKET",
                "status": "FILLED"
            }
            if "history" not in st.session_state:
                st.session_state.history = []
            st.session_state.history.append(order)
            st.success(f"Order placed → {side} {quantity} {symbol}")
        except Exception as e:
            st.error(f"Order failed: {str(e)}")

    # ── Order stats summary ──
    if "history" in st.session_state and st.session_state.history:
        total = len(st.session_state.history)
        buys = sum(1 for o in st.session_state.history if o.get("side") == "BUY")
        sells = total - buys
        st.markdown(f"""
        <div style="margin-top:20px; display:flex; gap:12px;">
            <div style="flex:1; padding:14px; background:rgba(0,229,160,0.04);
                        border:1px solid rgba(0,229,160,0.1); text-align:center;">
                <div style="font-size:22px; font-family:'Syne',sans-serif; font-weight:800;
                            color:#00e5a0;">{buys}</div>
                <div style="font-size:9px; letter-spacing:2px; color:rgba(200,214,229,0.4);">BUYS</div>
            </div>
            <div style="flex:1; padding:14px; background:rgba(255,77,106,0.04);
                        border:1px solid rgba(255,77,106,0.1); text-align:center;">
                <div style="font-size:22px; font-family:'Syne',sans-serif; font-weight:800;
                            color:#ff4d6a;">{sells}</div>
                <div style="font-size:9px; letter-spacing:2px; color:rgba(200,214,229,0.4);">SELLS</div>
            </div>
            <div style="flex:1; padding:14px; background:rgba(255,255,255,0.02);
                        border:1px solid rgba(200,214,229,0.08); text-align:center;">
                <div style="font-size:22px; font-family:'Syne',sans-serif; font-weight:800;
                            color:#c8d6e5;">{total}</div>
                <div style="font-size:9px; letter-spacing:2px; color:rgba(200,214,229,0.4);">TOTAL</div>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ------------------ RIGHT: DATA PANEL ------------------
with col2:

    # ── Live Price ──
    st.markdown('<div class="section-label">Market Data</div>', unsafe_allow_html=True)
    try:
        url = "https://api.binance.com/api/v3/ticker/24hr?symbol=BTCUSDT"
        data = requests.get(url, timeout=5).json()
        price_live = float(data['lastPrice'])
        change_pct = float(data['priceChangePercent'])
        high = float(data['highPrice'])
        low = float(data['lowPrice'])
        vol = float(data['volume'])
        color = "#00e5a0" if change_pct >= 0 else "#ff4d6a"
        arrow = "▲" if change_pct >= 0 else "▼"

        st.markdown(f"""
        <div class="card">
            <div class="price-label">BTC / USDT · Binance</div>
            <div class="price-display">${price_live:,.2f}</div>
            <div style="font-size:13px; color:{color}; margin-bottom:20px;">
                {arrow} {abs(change_pct):.2f}% (24h)
            </div>
            <div style="display:flex; gap:24px; flex-wrap:wrap;">
                <div>
                    <div style="font-size:9px; letter-spacing:2px; color:rgba(200,214,229,0.4); margin-bottom:2px;">24H HIGH</div>
                    <div style="font-size:14px; font-family:'Syne',sans-serif; font-weight:700; color:#c8d6e5;">${high:,.2f}</div>
                </div>
                <div>
                    <div style="font-size:9px; letter-spacing:2px; color:rgba(200,214,229,0.4); margin-bottom:2px;">24H LOW</div>
                    <div style="font-size:14px; font-family:'Syne',sans-serif; font-weight:700; color:#c8d6e5;">${low:,.2f}</div>
                </div>
                <div>
                    <div style="font-size:9px; letter-spacing:2px; color:rgba(200,214,229,0.4); margin-bottom:2px;">24H VOL</div>
                    <div style="font-size:14px; font-family:'Syne',sans-serif; font-weight:700; color:#c8d6e5;">{vol:,.1f} BTC</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    except Exception as e:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.warning(f"Live price unavailable — {e}")
        st.markdown("</div>", unsafe_allow_html=True)

    # ── Price Chart ──
    st.markdown('<div class="section-label" style="margin-top:8px;">Price Chart · 1m Candles</div>', unsafe_allow_html=True)
    try:
        url = "https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=1m&limit=60"
        klines = requests.get(url, timeout=5).json()
        closes = [float(k[4]) for k in klines]
        opens  = [float(k[1]) for k in klines]
        df = pd.DataFrame({
            "Close": closes,
            "Open":  opens
        })
        # Determine color based on trend
        import altair as alt
        df["index"] = range(len(df))
        df["color"] = df.apply(lambda r: "up" if r["Close"] >= r["Open"] else "down", axis=1)
        chart = alt.Chart(df).mark_line(
            strokeWidth=1.5,
            color="#00e5a0",
            interpolate="monotone"
        ).encode(
            x=alt.X("index:Q", axis=alt.Axis(
                labelColor="rgba(200,214,229,0.3)",
                gridColor="rgba(255,255,255,0.03)",
                domainColor="rgba(255,255,255,0.05)",
                title=None,
                labelFont="Space Mono"
            )),
            y=alt.Y("Close:Q", axis=alt.Axis(
                labelColor="rgba(200,214,229,0.3)",
                gridColor="rgba(255,255,255,0.03)",
                domainColor="rgba(255,255,255,0.05)",
                title=None,
                format="$.0f",
                labelFont="Space Mono"
            )),
            tooltip=["index:Q", "Close:Q"]
        ).properties(
            height=220,
            background="transparent"
        ).configure_view(
            strokeWidth=0,
            fill="transparent"
        )
        st.altair_chart(chart, use_container_width=True)
    except Exception as e:
        st.warning(f"Chart unavailable — {e}")

    # ── Order History ──
    st.markdown('<div class="section-label" style="margin-top:8px;">Order History</div>', unsafe_allow_html=True)
    if "history" in st.session_state and st.session_state.history:
        history_df = pd.DataFrame(st.session_state.history)
        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "side": st.column_config.TextColumn("SIDE", width="small"),
                "symbol": st.column_config.TextColumn("SYMBOL", width="medium"),
                "type": st.column_config.TextColumn("TYPE", width="medium"),
                "qty": st.column_config.NumberColumn("QTY", format="%.4f"),
                "price": st.column_config.TextColumn("PRICE"),
                "status": st.column_config.TextColumn("STATUS"),
            }
        )
    else:
        st.markdown("""
        <div style="padding:32px; text-align:center; border:1px dashed rgba(0,229,160,0.1);
                    color:rgba(200,214,229,0.25); font-size:11px; letter-spacing:2px;">
            NO ORDERS EXECUTED
        </div>
        """, unsafe_allow_html=True)