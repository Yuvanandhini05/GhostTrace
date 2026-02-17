from flask import Flask, render_template
from scanner import scan_network

app = Flask(__name__)

@app.route("/")
def home():

    devices = scan_network("192.168.1.1/24")

    return render_template("index.html", devices=devices)


if __name__ == "__main__":
    
    print("GhostTrace Dashboard Running...")
    print("Open browser: http://127.0.0.1:5000")
    
    app.run(debug=True)
