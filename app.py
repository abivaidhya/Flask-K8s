from flask import Flask
import redis
import os
import psycopg2
import time

app = Flask(__name__)
cache = redis.Redis(host=os.getenv('REDIS_HOST', 'redis'), port=6379)

@app.route('/')
def hello():
    try:
        visits = cache.incr('counter')
    except:
        visits = "Redis not connected"
    return f"Hello! Visits: {visits}"

def get_db_connection():
    while True:
        try:
            conn = psycopg2.connect(
                host="postgres",
                database="mydb",
                user="user",
                password="password"
            )
            return conn
        except:
            time.sleep(2)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)



