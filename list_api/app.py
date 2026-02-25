from flask import Flask, jsonify, request, Response
from pymongo import MongoClient
import os
import csv
from io import StringIO

app = Flask(__name__)

# Configure MongoDB connection
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
client = MongoClient(MONGO_URI)
db = client["tododb"]  # Database name (aligned with brevets)

def convert_to_csv(data, fields):
    """Helper function to convert list of dicts to CSV"""
    output = StringIO()
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    writer.writerows(data)
    return output.getvalue()

@app.route("/listAll", methods=["GET"])
@app.route("/listAll/<format>", methods=["GET"])
def list_all(format=None):
    try:
        data = list(db.tododb.find({}, {"_id": 0}))  # Exclude MongoDB IDs
        if format == "csv":
            fields = data[0].keys() if data else []
            csv_data = convert_to_csv(data, fields)
            return Response(csv_data, mimetype="text/csv")
        return jsonify(data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/listOpenOnly", methods=["GET"])
@app.route("/listOpenOnly/<format>", methods=["GET"])
def list_open_only(format=None):
    try:
        top_k = request.args.get("top", default=None, type=int)
        query = db.tododb.find({"open": {"$exists": True}}, {"_id": 0, "open": 1})
        if top_k:
            query = query.sort("open", 1).limit(top_k)  # Sort ascending and limit to top_k
        data = list(query)
        if format == "csv":
            csv_data = convert_to_csv(data, ["open"])
            return Response(csv_data, mimetype="text/csv")
        return jsonify(data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/listCloseOnly", methods=["GET"])
@app.route("/listCloseOnly/<format>", methods=["GET"])
def list_close_only(format=None):
    try:
        top_k = request.args.get("top", default=None, type=int)
        query = db.tododb.find({"close": {"$exists": True}}, {"_id": 0, "close": 1})
        if top_k:
            query = query.sort("close", 1).limit(top_k)  # Sort ascending and limit to top_k
        data = list(query)
        if format == "csv":
            csv_data = convert_to_csv(data, ["close"])
            return Response(csv_data, mimetype="text/csv")
        return jsonify(data), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
