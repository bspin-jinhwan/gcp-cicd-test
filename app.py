import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "<h1>Hello GCP CI/CD! - Version 3 버전쓰리 (자동배포성공) </h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))