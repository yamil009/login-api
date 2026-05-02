from flask import Flask, request, jsonify
import hashlib
import os

app = Flask(__name__)

# Usuarios hardcodeados (luego podemos agregar base de datos)
usuarios = {
    "admin": hashlib.sha256("1234".encode()).hexdigest()
}

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    
    if not data or "usuario" not in data or "password" not in data:
        return jsonify({"status": "error", "mensaje": "Faltan datos"})
    
    usuario = data["usuario"]
    password = hashlib.sha256(data["password"].encode()).hexdigest()
    
    if usuario in usuarios and usuarios[usuario] == password:
        return jsonify({"status": "ok", "mensaje": "Login correcto"})
    else:
        return jsonify({"status": "error", "mensaje": "Usuario o contraseña incorrectos"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
