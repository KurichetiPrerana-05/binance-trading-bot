# 🚀 Binance Futures Trading Bot (Testnet)

## 📌 Overview

This project is a simplified trading bot built using Python that interacts with the Binance Futures Testnet (USDT-M). It allows users to place MARKET and LIMIT orders via a command-line interface (CLI) with proper validation, logging, and error handling.

---

## ⚙️ Features

* ✅ Place MARKET and LIMIT orders
* ✅ Supports BUY and SELL operations
* ✅ CLI-based input using argparse
* ✅ Input validation for all parameters
* ✅ Structured modular code
* ✅ Logging of API requests, responses, and errors
* ✅ Exception handling for robustness
* ✅ Order status tracking with retry mechanism (handles testnet delays)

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
│── logs/
│   └── bot.log
│
│── main.py
│── requirements.txt
│── README.md
│── .env
```

---

## 🔑 Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd trading_bot
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Configure API Keys

Create a `.env` file:

```
API_KEY=your_testnet_api_key
API_SECRET=your_testnet_secret
BASE_URL=https://testnet.binancefuture.com
```

👉 Generate keys from:
https://testnet.binancefuture.com

---

## ▶️ How to Run

### 🔹 MARKET Order

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### 🔹 LIMIT Order

```bash
python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

---

## 📊 Sample Output

```
📥 ORDER REQUEST
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.001

📊 FINAL RESULT
🎯 Order executed successfully!
Order ID      : 123456
Status        : FILLED
Executed Qty  : 0.001
Average Price : 73998.00
```

---

## 📝 Logging

All logs are stored in:

```
logs/bot.log
```

Logs include:

* API requests
* API responses
* Errors

---

## ⚠️ Assumptions

* Binance Futures Testnet is used (not real trading)
* MARKET orders may initially show `NEW` due to testnet latency
* Retry mechanism ensures updated order status

---

## 🧠 Design Decisions

* Modular architecture for scalability
* Separate API, logic, validation, and CLI layers
* Retry-based order tracking to handle asynchronous execution
* Environment variables used for security

---

## 🎯 Bonus Feature Implemented

✔ Order status retry mechanism (auto-check until filled)

---


