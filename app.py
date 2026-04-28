from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy",
        "service": "cloud-native-app"
    })

@app.route('/users')
def users():
    return jsonify({
        "users": ["Alice", "Bob", "Charlie"]
    })

@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to Cloud Native App!",
        "version": "1.0.0"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)