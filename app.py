from flask import Flask, jsonify
from predictions import run_simulations

app = Flask(__name__)

@app.route("/predict")
def predict():
    data = run_simulations()
    return jsonify(data)

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000)