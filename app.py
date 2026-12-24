
from flask import Flask, jsonify

app = Flask(__name__)

# Given room details
rooms = [
    {"id": 101, "type": "Single", "price": 1500, "available": True},
    {"id": 102, "type": "Double", "price": 2500, "available": False},
    {"id": 103, "type": "Single", "price": 1800, "available": True},
    {"id": 104, "type": "Deluxe", "price": 3500, "available": True},
    {"id": 105, "type": "Double", "price": 2200, "available": False}
]

# 1. Hotel welcome message
@app.route('/')
def home():
    return jsonify({"message": "Welcome to Hotel Management API"})


# 2. Display all rooms
@app.route('/rooms', methods=['GET'])
def get_rooms():
    return jsonify(rooms)


# 3. Display room by ID
@app.route('/rooms/<int:room_id>', methods=['GET'])
def get_room(room_id):
    for room in rooms:
        if room["id"] == room_id:
            return jsonify(room)

    return jsonify({"message": "Room not found"}), 404


# 4. Display available rooms
@app.route('/available', methods=['GET'])
def available_rooms():
    result = []

    for room in rooms:
        if room["available"] == True:
            result.append(room)

    return jsonify(result)


# 5. Display total number of rooms
@app.route('/rooms/count', methods=['GET'])
def room_count():
    return jsonify({"total_rooms": len(rooms)})


# 6. Display rooms costing above Rs. 2000
@app.route('/expensive', methods=['GET'])
def expensive_rooms():
    result = []

    for room in rooms:
        if room["price"] > 2000:
            result.append(room)

    return jsonify(result)


# 7. Display single rooms
@app.route('/roomstype/<room_type>', methods=['GET'])
def get_room_type(room_type):
    result = []

    for room in rooms:
        if room["type"].lower() == room_type.lower():
            result.append(room)

    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
