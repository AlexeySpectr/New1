from flask import Flask, jsonify, render_template
import psycopg2
from psycopg2.extras import RealDictCursor

app = Flask(__name__) 

def get_connection():
      return psycopg2.connect(
            dbname="postgres",
            user="postgres",
            password="123",
            host="db",
            port="5432"
        )
   

# client = MongoClient("mongodb://root:example@mymongo:27017")
# db = client['crypto_database']
# collection = db['btc_usdt_prices']

@app.route('/data')
def get_data():
    try:
        conn=get_connection()
        cursor=conn.cursor(cursor_factory=RealDictCursor)

        cursor.execute("""SELECT timestamp,price FROM btc_usdt_prices 
                        ORDER BY timestamp DESC
                        LIMIT 50""")
        rows=cursor.fetchall()
        data=[{"timestamp":row["timestamp"].isoformat(),"price":float(row["price"])}for row in rows]
        cursor.close()
        conn.close()
        return jsonify(data)
    except Exception as e:
            return jsonify({"error":str(e)}),500

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
