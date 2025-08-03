import time
from datetime import datetime
import requests
import psycopg2


while True:
    try:
        conn=psycopg2.connect(
            dbname="postgres",
            user="postgres",
            password="123",
            host="db",
            port="5432"
        )
        break
    except Exception as e:
        print("Ожидание PostgreSQL",str(e))
        time.sleep(3)
cursor=conn.cursor()
url = "https://api.binance.com/api/v3/ticker/price"
params = {"symbol": "BTCUSDT"}

while True:
    try:
        response = requests.get(url, params=params)
        data = response.json()
        
        timestamp = datetime.now()
        price=float(data['price'])
        print(f"Price of BTC/USDT:{price} at {timestamp}")
        cursor.execute("""INSERT INTO btc_usdt_prices (symbol,price,timestamp)
                          VALUES (%s,%s,%s)""",(params["symbol"],price,timestamp))
        conn.commit()
        time.sleep(5)
    except Exception as e:
        print("Ошибка",e)
        time.sleep(5)