from flask import Flask, jsonify, request

app = Flask(__name__)

# Dummy data for 20 parked cars
cars_parked = [
    {"id": i, "car_number": f"CAR-{1000+i}", "status": "parked"}
    for i in range(1, 21)
]

# REST API endpoint
@app.route("/api/v1/carsparked", methods=["GET"])
def get_cars_parked():
    return jsonify({
        "count": len(cars_parked),
        "cars": cars_parked
    })

@app.route("/api/v1/carparkingfee", methods=["POST"])
def carParkingfee():
    try:
        # Parse JSON body from the request
        data = request.get_json()

        if not data or "vehicleNumber" not in data:
            return jsonify({"error": "vehicleNumber is required"}), 400

        vehicle_number = data["vehicleNumber"]

        # Dummy calculation of parking fee
        parking_fee = 100  # fixed fee, you can change logic here

        return jsonify({
            "vehicleNumber": vehicle_number,
            "parkingFee": parking_fee
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    # Runs on your local machine, port 5000
    app.run(host="0.0.0.0", port=5000, debug=True)
