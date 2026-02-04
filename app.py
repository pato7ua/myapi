from flask import Flask, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app) # This allows your website to talk to this API

@app.route('/hello', methods=['GET'])
def hello():
    return jsonify({
        "message": "Hello from the Cloud!",
        "assignment": "Task 2 Complete",
        "status": "Success"
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)