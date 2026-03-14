\# Binance Futures Trading Bot



Python CLI trading bot for Binance Futures Testnet.



Features

\- Market Orders

\- Limit Orders

\- BUY / SELL support

\- Logging system



Setup

pip install -r requirements.txt



Run Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01



Run Limit Order

python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 60000

