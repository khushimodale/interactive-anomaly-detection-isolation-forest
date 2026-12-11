from flask import Flask, request, jsonify, render_template
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import io

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/detect", methods=["POST"])
def detect_anomalies():

    try:
        file = request.files.get("file")

        contamination = float(request.form.get("contamination", 0.05))
        estimators = int(request.form.get("estimators", 100))

        if file is None:
            return jsonify({"error": "Please upload a CSV file"}), 400

        if not 0 < contamination <= 0.5:
            return jsonify({"error": "Contamination must be between 0 and 0.5"}), 400

        if estimators < 1 or estimators > 500:
            return jsonify({"error": "Estimators must be between 1 and 500"}), 400

        data = pd.read_csv(file)

        numeric_data = data.select_dtypes(include=np.number)

        if numeric_data.shape[1] < 2:
            return jsonify({
                "error": "Dataset must contain at least 2 numeric columns"
            }), 400

        if len(numeric_data) < 5:
            return jsonify({"error": "Dataset must contain at least 5 rows"}), 400

        numeric_data = numeric_data.replace([np.inf, -np.inf], np.nan)
        numeric_data = numeric_data.dropna()

        if len(numeric_data) < 5:
            return jsonify({"error": "Not enough valid numeric rows"}), 400

        scaler = StandardScaler()
        scaled_data = scaler.fit_transform(numeric_data)

        model = IsolationForest(
            contamination=contamination,
            n_estimators=estimators,
            random_state=42
        )

        predictions = model.fit_predict(scaled_data)
        scores = model.decision_function(scaled_data)

        results = numeric_data.copy()
        results["Anomaly_Label"] = np.where(
            predictions == -1, "Anomaly", "Normal"
        )
        results["Anomaly_Score"] = scores

        return jsonify({
            "success": True,
            "total_records": len(results),
            "anomalies": int((predictions == -1).sum()),
            "normal": int((predictions == 1).sum()),
            "columns": numeric_data.columns.tolist(),
            "results": results.to_dict(orient="records")
        })

    except Exception as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(debug=True)
