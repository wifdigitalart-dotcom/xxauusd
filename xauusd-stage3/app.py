from flask import Flask, jsonify
from backend.services.market_data import get_xauusd

app = Flask(__name__)

@app.route('/price')
def price():
    return jsonify(get_xauusd())

@app.route('/')
def index():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
