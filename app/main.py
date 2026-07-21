from flask import Flask, jsonify
import os
app=Flask(__name__)
@app.get("/healthz")
def healthz(): return jsonify(status="ok")
@app.get("/readyz")
def readyz(): return jsonify(status="ready")
@app.get("/")
def index(): return jsonify(service="demo-api", version=os.getenv("APP_VERSION","dev"))
@app.get("/metrics")
def metrics():
    return "demo_requests_total 1\n",200,{"Content-Type":"text/plain; version=0.0.4"}
if __name__=="__main__": app.run(host="0.0.0.0",port=8080)
