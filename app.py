"""Local Flask application for the Pahtama V2 demo."""
from flask import Flask, jsonify, request, render_template
from services.planning import ROUTES, SHOPS, COORDS, DEPOT, performance, plan_route

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024

@app.get("/")
@app.get("/Pahtama_Time_Coverage_Route_V2.html")
def home():
    return render_template("index.html")

@app.get("/api/demo")
def demo():
    return jsonify(routes=ROUTES, shops=SHOPS, coords=COORDS, depot=DEPOT)

@app.post("/api/plan")
def plan():
    try:
        data = request.get_json()
        if not isinstance(data, dict) or type(data.get("optimize")) is not bool:
            raise ValueError("Expected a JSON object with an optimize flag")
        metrics = performance(data["target"], data["actual"], data["total"], data["days"])
        route = plan_route(data["start"], data["pending"], data["optimize"])
        return jsonify(metrics=metrics, route=route)
    except (ValueError, TypeError, KeyError, OverflowError) as exc:
        return jsonify(error=str(exc)), 400

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=False)
