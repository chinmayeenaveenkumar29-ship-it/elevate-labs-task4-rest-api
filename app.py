from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory user storage
users = {
    1: {"name": "Chinmayee", "email": "chinmayee@example.com"},
    2: {"name": "Priya", "email": "priya@example.com"}
}

# GET all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)

# GET one user
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    return jsonify(users[user_id])

# POST add a new user
@app.route("/users", methods=["POST"])
def add_user():
    data = request.json
    new_id = max(users.keys(), default=0) + 1
    users[new_id] = data
    return jsonify({"id": new_id, "user": data}), 201

# PUT update a user
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    users[user_id].update(request.json)
    return jsonify(users[user_id])

# DELETE a user
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404
    deleted = users.pop(user_id)
    return jsonify({"deleted": deleted})

if __name__ == "__main__":
    app.run(debug=True)