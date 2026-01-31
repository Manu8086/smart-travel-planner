from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///travel.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Trip(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    destination = db.Column(db.String(100), nullable=False)
    days = db.Column(db.Integer, nullable=False)

@app.route("/trips", methods=["GET"])
def get_trips():
    trips = Trip.query.all()
    return jsonify([
        {"id": t.id, "destination": t.destination, "days": t.days}
        for t in trips
    ])

@app.route("/trips", methods=["POST"])
def add_trip():
    data = request.json
    trip = Trip(
        destination=data["destination"],
        days=data["days"]
    )
    db.session.add(trip)
    db.session.commit()
    return jsonify({"message": "Trip added successfully"}), 201

if __name__ == "__main__":
    # ✅ Flask 3 compatible DB initialization
    with app.app_context():
        db.create_all()

    app.run(debug=True)
