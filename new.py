from flask import Flask, request, jsonify

app = Flask(__name__)

# in memory database
users = []

# Create
@app.route('/add_user', methods=['POST'])
def add_user():
    data = request.get_json()

    user = {
        "id": data["id"],
        "name": data["name"],
        "age": data["age"]
    }

    users.append(user)

    return jsonify({
        "message": "User added successfully",
        "user": user
    }), 201


# UPDATE
@app.route('/update_user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    for user in users:
        if user["id"] == user_id:
            data = request.get_json()
            user["name"] = data.get("name", user["name"])
            user["age"] = data.get("age", user["age"])
            return jsonify({"message": "User updated successfully", "user": user}), 200
    return jsonify({"message": "User not found"}), 404


# DELETE
@app.route('/delete_user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    for user in users:
        if user["id"] == user_id:
            users.remove(user)
            return jsonify({"message": "User deleted successfully"}), 200
    return jsonify({"message": "User not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)
