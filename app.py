from flask import Flask, request, jsonify, abort

app = Flask(__name__)

# In-memory data store: dictionary with user_id as key and user info as value
users = {}

# GET all users
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(users)

# GET a single user by id
@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users.get(user_id)
    if user is None:
        abort(404, description="User not found")
    return jsonify(user)

# POST a new user
@app.route('/users', methods=['POST'])
def create_user():
    if not request.json or 'name' not in request.json or 'email' not in request.json:
        abort(400, description="Missing user data")
    user_id = max(users.keys(), default=0) + 1
    user = {
        'id': user_id,
        'name': request.json['name'],
        'email': request.json['email']
    }
    users[user_id] = user
    return jsonify(user), 201

# PUT to update an existing user
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = users.get(user_id)
    if user is None:
        abort(404, description="User not found")
    if not request.json:
        abort(400, description="Missing data")
    user['name'] = request.json.get('name', user['name'])
    user['email'] = request.json.get('email', user['email'])
    users[user_id] = user
    return jsonify(user)

# DELETE a user
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = users.pop(user_id, None)
    if user is None:
        abort(404, description="User not found")
    return jsonify({'result': True})

if __name__ == '__main__':
    app.run(debug=True)
