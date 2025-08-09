from flask import Flask
from envconfig import load_env_config
import os

# Load environment-specific config
load_env_config()

app = Flask(__name__)

@app.route("/")
def index():
    return f"Hello from {os.getenv('APP_NAME')} running in {os.getenv('ENV')} environment!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
