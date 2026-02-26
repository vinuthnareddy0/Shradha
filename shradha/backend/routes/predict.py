from flask import Blueprint, request, jsonify
from model.predictor import predict_grade

predict_bp = Blueprint("predict", __name__)

@predict_bp.route("/api/predict", methods=["POST"])
def predict():
    data = request.get_json()

    required = ["study_hours", "attendance", "past_failures", "prev_grade"]
    for field in required:
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    try:
        result = predict_grade(data)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@predict_bp.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200
