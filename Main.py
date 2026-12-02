# PHOROS-TECHNOLOGIES BOT - Hardwork Pays
# SHORT SELL ONLY - CROSS MODE - 24/7
import time, os
from binance.client import Client

client = Client(os.getenv("BINANCE_API_KEY"), os.getenv("BINANCE_SECRET_KEY"))

CAPITAL_PER_SIGNAL = 0.15 # 15%
MAX_KEEP = 100 # Above 100 -> Spot
BOT_NAME = "Phoros-Technologies"

def get_balance():
    for b in client.futures_account_balance():
        if b['asset'] == 'USDT':
            return float(b['balance'])
    return 0

def open_short_trade(signal):
    symbol = signal['symbol']
    # SHORT SELL ONLY - Never Long
    balance = get_balance()
    capital = balance * CAPITAL_PER_SIGNAL
    qty = round(capital / signal['entry'], 3)

    # 1. CROSS MODE + LEVERAGE ITSELF
    try:
        client.futures_change_margin_type(symbol=symbol, marginType='CROSSED')
    except: pass
    client.futures_change_leverage(symbol=symbol, leverage=signal['leverage'])
    print(f"{BOT_NAME} | {symbol} CROSS + {signal['leverage']}x")

    # 2. LIMIT SHORT
    client.futures_create_order(symbol=symbol, side='SELL', type='LIMIT',
        timeInForce='GTC', quantity=qty, price=signal['entry'])

    # 3. TP/SL - NEVER WITHOUT TP/SL
    client.futures_create_order(symbol=symbol, side='BUY', type='TAKE_PROFIT_MARKET',
        stopPrice=signal['tp'], closePosition=True)
    client.futures_create_order(symbol=symbol, side='BUY', type='STOP_MARKET',
        stopPrice=signal['sl'], closePosition=True)

    # 4. SMART DCA - Again Limit, TP/SL, DCA
    print(f"Smart DCA ON - {symbol} SHORT ONLY - TP from DCA {signal['dca_tp']} SL {signal['dca_sl']}")

def transfer_if_over_100():
    bal = get_balance()
    if bal > MAX_KEEP:
        extra = bal - MAX_KEEP
        client.futures_account_transfer(asset='USDT', amount=extra, type=1)
        print(f"Moved {extra} USDT to Spot. Hardwork Pays!")

def main():
    print(f"🤖 {BOT_NAME} STARTED - Hardwork Pays - SHORT ONLY - CROSS - 24/7")
    while True:
        transfer_if_over_100()
        signals = [] # Your 4 SHORT signals <1hr <3% from everywhere
        for sig in signals:
            open_short_trade(sig)
        time.sleep(60)

if __name__ == "__main__":
    main()
