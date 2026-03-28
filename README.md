# 📊 Crypto Market Analyzer

A real-time cryptocurrency dashboard built using Streamlit and CoinGecko API that provides live market data, interactive charts, and detailed coin insights.

---

## 🚀 Live Features

- 🔄 Real-time Data Updates (auto-refresh every 10 seconds)
- 🔍 Search & Filter cryptocurrencies by name or symbol
- 📊 Sortable Market Table (Price, 24h %, Market Cap)
- 🖼️ Coin Logos for better visual experience
- 📈 Interactive Price Charts
- 🔎 Detailed Coin View Page
- ⚡ Fast & Optimized API Calls (with caching + retry logic)

---

## 🧠 Tech Stack

- Frontend/UI: Streamlit
- Backend/Data Handling: Python, Pandas
- API: CoinGecko API
- Visualization: Plotly

---

## 📁 Project Structure

```text
CryptoMarketProject/
│
├── app.py                     # Main dashboard
├── requirements.txt          # Dependencies
├── README.md                 # Documentation
│
└── pages/
    └── 1_Coin_Details.py     # Detailed coin view

```

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/crypto-market-analyzer.git
cd crypto-market-analyzer
```

### 2️⃣ Create virtual environment (recommended)
```bash
python -m venv venv
venv\\Scripts\\activate   # Windows
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Run the app
```bash
streamlit run app.py
```

---

## 🌐 Usage

- Use the sidebar to select:
  - Currency (USD, EUR, INR)
  - Number of cryptocurrencies
- Use the search bar to find specific coins
- Click "Open Details" to view:
  - Live price chart
  - Historical data

---

## ⚠️ Notes
- CoinGecko API has rate limits → handled using caching and retry logic
- Recommended refresh interval: 10 seconds to avoid API throttling

---

## 🎯 Future Improvements
- 📥 Export data to CSV/Excel
- ⭐ Add favorites/watchlist
- 📊 Candlestick charts (OHLC)
- 🌙 Dark/Light theme toggle
- 🔔 Price alerts & notifications

---

👨‍💻 Author

Bhavesh Rode