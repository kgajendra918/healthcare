from flask import Blueprint, request, jsonify

chatbot_bp = Blueprint("chatbot", __name__)

def bot(msg):
    msg = msg.lower()
    if "hello" in msg:
        return "Hello! I am healthcare assistant."
    elif "appointment" in msg:
        return "You can book appointment from our website."
    else:
        return "Please consult doctor for serious issues."

@chatbot_bp.route("/chat", methods=["POST"])
def chat():
    msg = request.json["message"]
    return jsonify({"reply": bot(msg)})
