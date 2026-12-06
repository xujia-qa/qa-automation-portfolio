from flask import Flask, jsonify, request

app = Flask(__name__)

USERS = {"xujia": "123456"}
TOKENS = {}


@app.route("/")
def index():
    return jsonify({"msg": "ok", "service": "mock-api"})


@app.route("/login", methods=["POST"])
def login():
    body = request.get_json()
    username = body.get("username")
    password = body.get("password")
    if USERS.get(username) != password:
        return jsonify({"code": 401, "msg": "账号或密码错误"}), 401
    token = "token-" + username
    TOKENS[token] = username
    return jsonify({"code": 0, "msg": "success", "data": {"token": token}})


@app.route("/profile", methods=["GET"])
def profile():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return jsonify({"code": 401, "msg": "缺少 token"}), 401
    token = auth.replace("Bearer ", "")
    username = TOKENS.get(token)
    if not username:
        return jsonify({"code": 401, "msg": "token 无效"}), 401
    return jsonify({"code": 0, "data": {"username": username, "role": "qa"}})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)