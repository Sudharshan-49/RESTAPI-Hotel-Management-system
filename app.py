from flask import Flask, jsonify

app = Flask(__name__)

# Step 1: Given room data
rooms = [
    {"room_id": 101, "type": "Single", "price": 1500, "available": True},
    {"room_id": 102, "type": "Double", "price": 2500, "available": False},
    {"room_id": 103, "type": "Deluxe", "price": 4000, "available": True},
    {"room_id": 104, "type": "Single", "price": 1500, "available": True},
    {"room_id": 105, "type": "Suite", "price": 6000, "available": False}
]


# 1. Display hotel welcome message
@app.route('/', methods=['GET'])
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
        if room["room_id"] == room_id:
            return jsonify(room)

    return jsonify({"message": "Room not found"}), 404


# 4. Display available rooms
@app.route('/available', methods=['GET'])
def available_rooms():
    available = []

    for room in rooms:
        if room["available"] == True:
            available.append(room)

    return jsonify(available)


# 5. Display booked rooms
@app.route('/unavailable', methods=['GET'])
def unavailable_rooms():
    unavailable = []

    for room in rooms:
        if room["available"] == False:
            unavailable.append(room)

    return jsonify(unavailable)


# 6. Display total room count
@app.route('/rooms/count', methods=['GET'])
def room_count():
    return jsonify({"total_rooms": len(rooms)})


# Run Flask application
if __name__ == '__main__':
    app.run(debug=True)