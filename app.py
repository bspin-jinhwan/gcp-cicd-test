import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    secret_val = os.environ.get("MY_SECRET", "시크릿 미설정")
    return f"<h1>Hello GCP CI/CD! - Version 5</h1><p>Secret 값: {secret_val}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))