from flask import Flask, jsonify, request
from flask_cors import CORS
from datastructures import FamilyStructure

app = Flask(__name__)
CORS(app)

# Inicializar family
jackson_family = FamilyStructure("Jackson")

# Agregar miembros iniciales
jackson_family.add_member({
    "first_name": "John",
    "age": 33,
    "lucky_numbers": [7, 13, 22]
})

jackson_family.add_member({
    "first_name": "Jane",
    "age": 35,
    "lucky_numbers": [10, 14, 3]
})

jackson_family.add_member({
    "first_name": "Jimmy",
    "age": 5,
    "lucky_numbers": [1]
})


# 1. Obtener (GET)todos los miembros
@app.route('/members', methods=['GET'])
def get_all_members():
    try:
        members = jackson_family.get_all_members()
        return jsonify(members), 200
    except:
        return jsonify({"error": "Server error"}), 500


# 2. Obtener(GET)un solo miembro por ID
@app.route('/members/<int:member_id>', methods=['GET'])
def get_member(member_id):
    try:
        member = jackson_family.get_member(member_id)
        if member:
            return jsonify(member), 200
        return jsonify({"error": "Member not found"}), 400
    except:
        return jsonify({"error": "Server error"}), 500


# 3. Agregar(POST)un miembro
@app.route('/members', methods=['POST'])
def add_member():
    try:
        body = request.get_json()

        if not body:
            return jsonify({"error": "Invalid JSON"}), 400

        new_member = jackson_family.add_member(body)
        return jsonify(new_member), 200

    except:
        return jsonify({"error": "Server error"}), 500


# 4. Eliminar(DELETE)un miembro
@app.route('/members/<int:member_id>', methods=['DELETE'])
def delete_member(member_id):
    try:
        deleted = jackson_family.delete_member(member_id)
        if deleted:
            return jsonify({"done": True}), 200
        return jsonify({"error": "Member not found"}), 400

    except:
        return jsonify({"error": "Server error"}), 500



if __name__ == '__main__':
    app.run(debug=True)
