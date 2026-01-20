from flask import Flask, request
from starter_interview_swe_python.db import add_reading, get_reading, Reading, database


app = Flask(__name__)

PORT = 3000

@app.post("/data")
def post_data():

    raw_data = request.data.decode("utf-8")
    rows = raw_data.split("\n")

    for row in rows:
        timestamp, metric, value  = row.split(" ")

        reading = Reading(timestamp, metric, value)
        add_reading(reading.key, reading)

    return {"success": True}

@app.get("/data")
def get_data():
    date_from = request.args.get("from", "")
    date_to = request.args.get("to", "")



    return {"success": False}

if __name__ == "__main__":
    app.run(port=PORT)
