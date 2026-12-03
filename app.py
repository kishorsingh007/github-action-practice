#This is the python flask code by to verify the working of lintr
import time
from flask import Flask, jsonify
# Example imports for a database or cache
# import psycopg2
# import redis

app = Flask(__name__)
START_TIME = time.time()

def check_database():
    try:
        # Replace with your actual DB ping (e.g., db.session.execute(text('SELECT 1')))
        return True, "ok"
    except Exception as e:
        return False, str(e)

@app.route('/health/ready', methods=['GET'])
def readiness_check():
    db_ok, db_msg = check_database()
    
    status_code = 200 if db_ok else 503
    response = {
        "status": "healthy" if db_ok else "unhealthy",
        "uptime_seconds": round(time.time() - START_TIME, 2),
        "checks": {
            "database": db_msg
        }
    }
    return jsonify(response), status_code

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
