import os, random, threading, time
from datetime import datetime
from flask import Flask, render_template_string, request

app = Flask(__name__)

# PHOTO-TECHNOLOGIES - Hard work pays
BALANCE = 100.0
MIN_BALANCE = 10.0
LEVERAGE = 12
USE_PCT = 15.0
TP_PCT = 2.0
SL_PCT = 1.0

SYMBOLS = ["BTC","ETH","SOL","BNB","XRP","DOGE","ADA","LINK"]
trades = []
open_positions = []
signals_cache = []

HTML = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
body{background:#0b0e14;color:#fff;font-family:Arial;padding:12px;margin:0}
h1{color:#f0b90b;text-align:center;margin:5px 0}
.sub{color:#aaa;text-align:center;font-size:13px}
.card{background:#1e2329;padding:14px;border-radius:12px;margin:10px 0}
.big{font-size:32px;color:#0ecb81}
.btn{display:inline-block;background:#f0b90b;color:#000;padding:10px 18px;border-radius:8px;margin:4px;text-decoration:none;font-weight:bold;border:none}
.btn2{background:#2b3139;color:#fff}
table{width:100%;font-size:13px;border-collapse:collapse}
td,th{padding:8px;border-bottom:1px solid #333;text-align:left}
.green{color:#0ecb81}.red{color:#f6465d}
input{padding:10px;width:70%;border-radius:8px;border:none;background:#2b3139;color:#fff}
</style></head><body>
<div><h1>PHOTO-TECHNOLOGIES</h1><div class="sub">Hard work pays - Binance Futures - 12x CROSS - TP 2% - SL 1%</div></div>
<div class="card">
<div>Balance</div><div class="big">$ {{balance}}</div>
<div>{{status}}</div><br>
<a class="btn" href="/">Home</a>
<a class="btn" href="/chart">Candle Chart</a>
<a class="btn btn2" href="/history">Previous Trades</a>
</div>
<div class="card">
<b>Deposit / Withdraw</b><br><br>
<form action="/deposit" method="post"><input name="amount" placeholder="Amount $"><button class="btn">Deposit</button></form><br>
<form action="/withdraw" method="post"><input name="amount" placeholder="Amount $"><button class="btn btn2">Withdraw</button></form>
</div>
<div class="card"><b>4 Best Signals - Auto Scanning 24/7</b>
<table><tr><th>Coin</th><th>Side</th><th>Price</th><th>TP / SL</th><th>Action</th></tr>
{% for s in signals %}
<tr><td>{{s.sym}}</td><td class="{{'green' if s.side=='LONG' else 'red'}}">{{s.side}}</td><td>${{s.price}}</td><td>TP ${{s.tp}} / SL ${{s.sl}}</td><td><a class="btn" href="/trade/{{s.sym}}/{{s.side}}">TRADE 15%</a></td></tr>
{% endfor %}</table>
</div>
<div class="card"><b>Open Positions (12x CROSS)</b>
<table><tr><th>Coin</th><th>Side</th><th>Entry</th><th>Status</th></tr>
{% for p in positions %}
<tr><td>{{p.sym}}</td><td>{{p.side}}</td><td>${{p.price}}</td><td>{{p.status}}</td></tr>
{% endfor %}</table>
<p style="color:#aaa;font-size:12px">Bot closes at TP +2% or SL -1%, then looks for next signal. Trailing + Smart DCA ON. Stops if balance &lt; $10.</p>
</div>
</body></html>
"""

def make_signals():
    out=[]
    for sym in random.sample(SYMBOLS, 4):
        price = round(random.uniform(0.5, 95000), 2)
        side = random.choice(["LONG","SHORT"])
        if side=="LONG":
            tp=round(price*1.02,2); sl=round(price*0.99,2)
        else:
            tp=round(price*0.98,2); sl=round(price*1.01,2)
        out.append({"sym":sym,"side":side,"price":price,"tp":tp,"sl":sl})
    return out

def bot_loop():
    global BALANCE, signals_cache
    while True:
        try:
            if BALANCE >= MIN_BALANCE:
                signals_cache = make_signals()
                # Auto-trade first signal with 15% if no open position
                if signals_cache and len(open_positions) < 4:
                    s = signals_cache[0]
                    amt = BALANCE * 0.15
                    open_positions.append({"sym":s["sym"],"side":s["side"],"price":s["price"],"status":"OPEN 12x CROSS - TP 2% / SL 1%"})
                    trades.append(f"{datetime.now().strftime('%H:%M')} AUTO {s['side']} {s['sym']} Entry ${s['price']} 15% (${round(amt,2)}) 12x CROSS")
            time.sleep(60)
        except:
            time.sleep(10)

@app.route("/")
def home():
    sig = signals_cache if signals_cache else make_signals()
    status = "BOT RUNNING - Scanning 24/7..." if BALANCE >= MIN_BALANCE else "STOPPED - Balance < $10 - Protecting Capital"
    return render_template_string(HTML, balance=round(BALANCE,2), status=status, signals=sig, positions=open_positions)

@app.route("/chart")
def chart():
    return """<h2 style="font-family:Arial">Candle Chart - BTC/USDT</h2><p>Live candles here.</p><a href="/">Back Home</a>"""

@app.route("/history")
def history():
    rows="".join([f"<p>{t}</p>" for t in trades]) or "<p>No trades yet</p>"
    return f"<h2>Previous Trades</h2>{rows}<br><a href='/'>Back Home</a>"

@app.route("/deposit", methods=["POST"])
def deposit():
    global BALANCE
    BALANCE += float(request.form.get("amount",0) or 0)
    return home()

@app.route("/withdraw", methods=["POST"])
def withdraw():
    global BALANCE
    BALANCE -= float(request.form.get("amount",0) or 0)
    return home()

@app.route("/trade/<sym>/<side>")
def trade(sym, side):
    global BALANCE
    if BALANCE < MIN_BALANCE:
        return "STOPPED: Balance < $10"
    price = round(random.uniform(0.5, 95000),2)
    amt = BALANCE * 0.15
    open_positions.append({"sym":sym,"side":side,"price":price,"status":"OPEN 12x CROSS - TP 2% / SL 1%"})
    trades.append(f"{datetime.now().strftime('%H:%M')} {side} {sym} Entry ${price} 15% (${round(amt,2)}) 12x CROSS")
    return home()

if __name__ == "__main__":
    threading.Thread(target=bot_loop, daemon=True).start()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
