from flask import Flask, request, jsonify
from datetime import date, timedelta
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


def error_handling(data):
    
    if data is None:
        return "Request body must be JSON"
    
    elif "days" not in data:
        return "'days' is required"
    
    elif isinstance(data["days"], int) is False or data["days"] <= 0:
        return "'days' must be a positive number"

    elif "items" not in data or isinstance(data["items"], list) is False:
        return "Items must be a list"
    
    else:
        return None


@app.route("/stale", methods=["POST"])
def find_stale():
    data = request.get_json(silent=True)

    error = error_handling(data)
    if error is not None:
        return jsonify({"error": error}), 400

    days = data["days"]
    items = data["items"]
    today = date.today()
    cutoff = today - timedelta(days=days)
    stale_items = []

    for i in items:
        if cutoff > date.fromisoformat(i["lastUsed"]):
            stale_items.append(i)

    stale_items.sort(key=lambda trick: trick["lastUsed"])

    return jsonify({"staleItems": stale_items})




if __name__ == "__main__":
    app.run(port=5007)