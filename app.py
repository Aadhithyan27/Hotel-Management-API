
from flask import Flask, jsonify

app = Flask(__name__)

rooms = [
    {"room_id": 101, "type": "Single", "price": 1500, "available": True},
    {"room_id": 102, "type": "Double", "price": 2500, "available": False},
    {"room_id": 103, "type": "Deluxe", "price": 4000, "available": True},
    {"room_id": 104, "type": "Single", "price": 1500, "available": True},
    {"room_id": 105, "type": "Suite", "price": 6000, "available": False}
]

@app.route('/')
def home():
    return jsonify({"message": "Welcome to Hotel Management API"})

@app.route('/rooms')
def get_rooms():
    return jsonify(rooms)

@app.route('/rooms/<int:room_id>')
def get_room(room_id):
    for room in rooms:
        if room["room_id"] == room_id:
            return jsonify(room)
    return jsonify({"message": "Room not found"}), 404

@app.route('/available')
def available_rooms():
    available = []
    for room in rooms:
        if room["available"] == True:
            available.append(room)
    return jsonify(available)

@app.route('/unavailable')
def unavailable_rooms():
    unavailable = []
    for room in rooms:
        if room["available"] == False:
            unavailable.append(room)
    return jsonify(unavailable)

@app.route('/rooms/count')
def room_count():
    return jsonify({"total_rooms": len(rooms)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)

