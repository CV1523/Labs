# internal_api.py - Simulates internal API services
from flask import Flask, request, jsonify

app = Flask(__name__)

# Internal database simulation
USERS = {
    "admin": {"password": "admin123", "role": "administrator", "api_key": "sk-12345"},
    "user1": {"password": "pass123", "role": "user", "api_key": "sk-67890"}
}

@app.route('/api/users')
def list_users():
    return jsonify({"users": list(USERS.keys())})

@app.route('/api/user/<username>')
def get_user(username):
    if username in USERS:
        return jsonify(USERS[username])
    return jsonify({"error": "User not found"}), 404

@app.route('/api/admin/config')
def admin_config():
    # Check if request is from localhost
    if request.remote_addr == '127.0.0.1':
        return jsonify({
            "database_url": "postgresql://localhost:5432/production",
            "redis_host": "localhost",
            "api_secret": "super-secret-key-12345",
            "encryption_key": "aes-256-key-here"
        })
    return jsonify({"error": "Unauthorized"}), 403

@app.route('/api/health')
def health():
    return jsonify({"status": "healthy", "version": "2.0.0"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8090)