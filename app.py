from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "").lower().strip()

    if not message:
        return jsonify({"reply": "Please enter a health-related question."})

    if "fever" in message:
        reply = "Fever is a temporary increase in body temperature. Rest, drink enough fluids, and monitor your temperature. If the fever is severe, persistent, or accompanied by serious symptoms, consult a healthcare professional."

    elif "headache" in message:
        reply = "Headaches can have many causes such as dehydration, lack of sleep, stress, or illness. Rest and stay hydrated. If the headache is sudden, severe, or unusual, seek medical attention."

    elif "cold" in message or "cough" in message:
        reply = "For common cold or cough symptoms, adequate rest and fluids may help. If symptoms are severe, persistent, or causing breathing difficulty, consult a healthcare professional."

    elif "diabetes" in message:
        reply = "Diabetes is a condition in which blood glucose levels become too high. Healthy eating, physical activity, monitoring blood glucose, and medical advice are important for managing it."

    elif "blood pressure" in message or "bp" in message:
        reply = "Blood pressure is the force of blood against the walls of your arteries. Regular monitoring and advice from a healthcare professional are important, especially when readings are consistently high or low."

    elif "healthy diet" in message or "diet" in message:
        reply = "A balanced diet generally includes vegetables, fruits, whole grains, protein sources, and adequate water. Individual dietary needs can vary."

    elif "hello" in message or "hi" in message:
        reply = "Hello! I am HealthCare MediaBot. You can ask me general health-related questions."

    else:
        reply = "I can provide general health information about topics such as fever, headache, cough, diabetes, blood pressure, diet, and healthy lifestyle. For diagnosis or treatment, please consult a qualified healthcare professional."

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)