# 🚀 Binance Futures Trading Bot (Testnet)

A full-stack trading bot built with Python that interacts with the Binance Futures Testnet (USDT-M).
It supports CLI-based trading, advanced order types, and a modern Streamlit UI dashboard with live market data.

---

## 📌 Features

### 🧠 Core Functionality

* ✅ Place MARKET and LIMIT orders
* ✅ Support BUY and SELL operations
* ✅ CLI-based interaction using argparse
* ✅ Input validation and error handling
* ✅ Logging of API requests, responses, and errors

---

### ⚡ Advanced Features

* 🔥 Stop-Limit order support
* 🔄 Retry-based order status tracking
* 📈 Real-time BTC price fetching
* 📊 Live price chart visualization

---

### 💻 User Interface

* 🌙 Dark-themed Streamlit dashboard
* 📊 Live BTC price display
* 📈 Real-time price chart (1-minute candles)
* 📜 Order history tracking

---

## 🗂️ Project Structure

```
trading_bot/
│── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   ├── cli.py
│
│── ui/
│   └── app.py
│
│── logs/
│   └── bot.log
│
│── main.py
│── requirements.txt
│── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/binance-trading-bot.git
cd binance-trading-bot
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Configure API Keys

Create a `.env` file:

```
API_KEY=your_testnet_api_key
API_SECRET=your_testnet_secret_key
BASE_URL=https://testnet.binancefuture.com
```

👉 Get keys from: https://testnet.binancefuture.com

---

## ▶️ Usage

### 🔹 Run CLI Bot

#### MARKET Order

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

#### LIMIT Order

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 75000
```

#### STOP-LIMIT Order

```bash
python main.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 75000 --stop_price 74500
```

---

### 💻 Run Streamlit UI

```bash
python -m streamlit run ui/app.py
```

---

## 📊 Sample Output

```
🎯 Order executed successfully!
Order ID      : 13036376995
Status        : FILLED
Executed Qty  : 0.0010
Average Price : 73905.50
```

---

## 📝 Logging

Logs are stored in:

```
logs/bot.log
```

Includes:

* API requests
* API responses
* Errors

---

## ⚠️ Assumptions

* Uses Binance Futures Testnet (not real funds)
* MARKET orders execute instantly
* LIMIT/STOP orders depend on market conditions
* Testnet may delay order execution

---

## 🎯 Bonus Features Implemented

✔ Stop-Limit Orders
✔ Enhanced CLI UX (interactive prompts)
✔ Streamlit UI Dashboard

---

## 💡 Design Highlights

* Modular architecture (separation of concerns)
* Clean CLI + UI integration
* Real-time data handling
* Robust error handling & logging


