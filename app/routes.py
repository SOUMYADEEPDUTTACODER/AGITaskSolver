from flask import Blueprint, request, jsonify
from app.solver.model import solve_arc_task

arc_bp = Blueprint('arc_api', __name__)

@arc_bp.route('/predict', methods=['POST'])
def predict():
    try:
        task = request.get_json()
        if not task:
            return jsonify({'error': 'Invalid or missing JSON'}), 400

        prediction = solve_arc_task(task)
        return jsonify({'prediction': prediction})

    except Exception as e:
        return jsonify({'error': str(e)}), 500
