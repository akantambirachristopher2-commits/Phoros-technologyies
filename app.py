# Phoros-Technologies - Home Page Only
# Hardwork pays
import os
from flask import Flask, render_template_string, jsonify, request

app = Flask(__name__)

# Home Page Settings
current_coin = "BTCUSDT"
balance = {"futures": 125.50, "spot": 0.0}

HOME_HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Phoros-Technologies - Hardwork pays</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{background:#0d1117;color:white;font-family:Arial;text-align:center;padding:10px}
h1{color:#f0b90b;margin:5px} h3{color:#00ff88}
button{padding:15px;margin:8px;font-size:18px;border:none;border-radius:10px;width:90%;max-width:300px}
.withdraw{background:#ff4444;color:white}
.deposit{background:#00c853;color:white}
.balance{background:#2962ff;color:white}
.box{background:#161b22;padding:15px;border-radius:12px;margin:10px auto;max-width:600px}
select{padding:12px;font-size:16px;width:90%;max-width:300px;border-radius:10px}
</style>
</head>
<body>
<h1>Phoros-Technologies</h1>
<h3>Hardwork pays</h3>
<p>CRAB MODE - SHORT ONLY | Leverage 15x | 15% per Trade | Any Coin</p>

<div class="box">
<h3>Live Candles - <span id="coinName">{{ coin }}</span></h3>
<select id="coinSelect" onchange="changeCoin()">
  <option value="BINANCE:BTCUSDT">BTC/USDT</option>
  <option value="BINANCE:ETHUSDT">ETH/USDT</option>
  <option value="BINANCE:SOLUSDT">SOL/USDT</option>
  <option value="BINANCE:BNBUSDT">BNB/USDT</option>
  <option value="BINANCE:XRPUSDT">XRP/USDT</option>
  <option value="BINANCE:DOGEUSDT">DOGE/USDT</option>
  <option value="BINANCE:ADAUSDT">ADA/USDT</option>
  <option value="BINANCE:LINKUSDT">LINK/USDT</option>
</select>
<br><br>
<div id="chart" style="height:400px"></div>
<script src="https://s3.tradingview.com/tv.js"></script>
<script>
function loadChart(symbol){
  document.getElementById('coinName').innerText = symbol.replace('BINANCE:','');
  new TradingView.widget({
    "width": "100%", "height": 400,
    "symbol": symbol,
    "interval": "15",
    "timezone": "Africa/Kampala",
    "theme": "dark", "style": "1", "locale": "en",
    "container_id": "chart"
  });
}
function changeCoin(){
  let s = document.getElementById('coinSelect').value;
  document.getElementById('chart').innerHTML = "";
  loadChart(s);
  fetch('/set_coin?coin='+s);
}
loadChart("BINANCE:{{ coin }}");
</script>
</div>

<div class="box">
<h3>Balance: <span id="bal">Loading...</span> USDT</h3>
<button class="withdraw" onclick="action('withdraw')">Withdraw</button><br>
<button class="deposit" onclick="action('deposit')">Deposit</button><br>
<button class="balance" onclick="showBalance()">Show Balance</button>
<p id="msg"></p>
</div>

<div class="box">
<h3>4 Signals - Short Term - Any Coin</h3>
<p>Signal 1: Less than 1 Hour<br>Signal 2: Less than 1 Hour<br>Signal 3: Less than 3 Hours<br>Signal 4: Less than 3 Hours</p>
<p>After TP or SL hits, close and open next signal.<br>
If balance reaches 100 USDT, transfer to Spot.<br>
Never trade below 100 USDT.</p>
</div>

<script>
function showBalance(){
  fetch('/balance').then(r=>r.json()).then(d=>{
    document.getElementById('bal').innerText = d.futures;
    document.getElementById('msg').innerText = "Futures: " + d.futures + " USDT | Spot: " + d.spot + " USDT";
  });
}
function action(type){
  let a = prompt("How much USDT to " + type + "?");
  if(a) document.getElementById('msg').innerText = type + ": " + a + " USDT - Connect Binance to complete.";
}
showBalance();
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HOME_HTML, coin=current_coin)

@app.route("/balance")
def get_balance():
    return jsonify(balance)

@app.route("/set_coin")
def set_coin():
    global current_coin
    c = request.args.get("coin", "BINANCE:BTCUSDT").replace("BINANCE:", "")
    current_coin = c
    return jsonify({"coin": current_coin})

@app.route("/health")
def health():
    return "OK - Home Page Running"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
