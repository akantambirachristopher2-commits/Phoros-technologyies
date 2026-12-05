import os, random
from datetime import datetime
from flask import Flask, render_template_string, request

app = Flask(__name__)

# PHOTO-TECHNOLOGIES - Hard work pays
BALANCE = 100.0
MIN_BALANCE = 10.0
LEVERAGE = 12
TP_PCT = 2.0
SL_PCT = 1.0

SYMBOLS = ["BTC","ETH","SOL","BNB","XRP","DOGE","ADA","LINK"]
trades = []
open_positions = []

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
<div class="card"><b>4 Best Signals - Auto Scanning</b>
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
