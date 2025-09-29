from flask import Flask, request, jsonify
from flask_cors import CORS
from google.oauth2 import id_token
from google.auth.transport import requests

app = Flask(__name__)
CORS(app)  # allow frontend React to connect

GOOGLE_CLIENT_ID = "YOUR_GOOGLE_CLIENT_ID_HERE"

@app.route("/google-login", methods=["POST"])
def google_login():
    token = request.json.get("token")

    try:
        idinfo = id_token.verify_oauth2_token(token, requests.Request(), GOOGLE_CLIENT_ID)

        user_info = {
            "name": idinfo.get("name"),
            "email": idinfo.get("email"),
            "picture": idinfo.get("picture"),
            "sub": idinfo.get("sub")
        }

        return jsonify({"status": "success", "user": user_info})

    except ValueError:
        return jsonify({"status": "error", "message": "Invalid token"}), 400

if __name__ == "__main__":
    app.run(debug=True)
