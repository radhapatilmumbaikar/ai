# =============================================
# Backend: stock_backend.py
# Frontend: stock.html
# Connected via: fetch('/api/stock') → POST
# =============================================
# RUN COMMAND:
#   pip install flask
#   python stock_backend.py
# Then open: http://localhost:5005
# =============================================

from flask import Flask, request, jsonify, send_file
app = Flask(__name__)

@app.route('/')
def home(): return send_file('stock.html')

@app.route('/api/stock', methods=['POST'])
def stock():
    d = request.json
    m, b = d.get('market'), int(d.get('budget', 0))

    if m == "up":       status, sug, rec = "Bull Market", "Buy Stocks", ("IT and Banking" if b >= 50000 else "Small Cap Stocks")
    elif m == "down":   status, sug, rec = "Bear Market", "Sell Stocks", "N/A"
    elif m == "stable": status, sug, rec = "Stable", "Hold Stocks", "N/A"
    else:               status, sug, rec = "Unknown", "Invalid Trend", "N/A"

    return jsonify(investor_name=d.get('investor'), investment_amount=b, market_status=status, suggestion=sug, recommended_stocks=rec, analysis="Trading Analysis Completed")

if __name__ == '__main__':
    app.run(port=5005, debug=True)

# RUN: python stock_backend.py
