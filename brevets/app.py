import arrow
import configparser
import flask
import logging
import os

import acp_times
import config

from bson.json_util import dumps, loads
from bson import ObjectId
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient


app = Flask(__name__)

# Load configuration
config = configparser.ConfigParser()
config.read("app.ini")

# Connect to MongoDB (update as needed)
mongo_uri = os.environ.get("MONGO_URI", "mongodb://localhost:27017/")
if mongo_uri:
    client = MongoClient(mongo_uri)
else:
    client = MongoClient("localhost", 27017)

db = client.tododb  # FIXME


@app.route("/")
def todo():
    _items = db.tododb.find()
    items = [item for item in _items]

    return render_template("calc.html", items=items)
    
@app.route("/submit", methods=["POST"]) 
def submit(): 
    try: 
        controle_times = request.json.get("controle_times") 
        if not controle_times: 
            return jsonify({"error": "No controle times provided"}), 400 
        db.tododb.delete_many({}) 
        for controle in controle_times: 
            db.tododb.insert_one(controle)
            print("Inserted into db.tododb:", controle)
            
        return jsonify({"message": "Controle times submitted successfully"}), 200 
    except Exception as e: 
        return jsonify({"error": str(e)}), 500 
        
@app.route("/display", methods=["GET"])
def display():
    data = list(db.tododb.find({})) 
    for record in data: 
        record["_id"] = str(record["_id"]) 
    print("Data to be returned:", data)
    return jsonify(data) 
    
    '''
    try:
        # Retrieve all entries from the database
        all_items = list(db.tododb.find())
        return jsonify(loads(dumps(all_items))), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    ''' 

'''
@app.route("/new", methods=["POST"])
def new():
    item_doc = {
        "name": request.form["name"],
        "description": request.form["description"],
    }
    db.tododb.insert_one(item_doc)

    return redirect(url_for("todo"))
 '''
 
@app.route("/_calc_times")
def _calc_times():
    """
    Calculates open/close times from miles, using rules
    described at https://rusa.org/octime_alg.html.
    Expects one URL-encoded argument, the number of miles.
    """
    app.logger.debug("Got a JSON request")
    # Format: { km: km, begin_date: begin_date, begin_time: begin_time, distance: distance }
    dist_km = request.args.get("dist_km", -1, type=float)
    brevet_dist_km = request.args.get("distance", -1, type=int)
    begin_date = request.args.get("begin_date", "0000-00-00", type=str)
    begin_time = request.args.get("begin_time", "00:00", type=str)

    # Covert the start time to ISO 8601 format
    begin_ts = arrow.get(begin_date + " " + begin_time, "YYYY-MM-DD HH:mm").isoformat()

    app.logger.debug(
        f"request.args: {request.args}, dist_km={dist_km}, begin_ts={begin_ts}"
    )
    try:
        open_time = acp_times.open_time(dist_km, brevet_dist_km, begin_ts)
        close_time = acp_times.close_time(dist_km, brevet_dist_km, begin_ts)
    except ValueError as err:
        message = str(err)
        app.logger.debug(f"ValueError: {message}")
        result = {"error": message}
        return flask.jsonify(result=result)

    open_close = {"open": open_time, "close": close_time}
    app.logger.debug(f"result: {open_close}")
    return flask.jsonify(result=open_close)



if __name__ == "__main__":
    # Get the port number from the config
    port = config.getint("server", "port")
    app.run(host="0.0.0.0", debug=True, port=port)
