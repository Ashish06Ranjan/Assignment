from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename

import os

from chatbot import ask_question, create_vectorstore

app = Flask(__name__)

UPLOAD_FOLDER = "documents"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    question = data["question"]

    answer = ask_question(question)

    return jsonify({
        "answer": answer
    })


@app.route("/upload", methods=["POST"])
def upload():

    if "file" not in request.files:
        return jsonify({
            "message": "No file selected."
        }), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({
            "message": "No file selected."
        }), 400

    filename = secure_filename(file.filename)

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

    file.save(filepath)

    # Rebuild FAISS vector database
    create_vectorstore()

    return jsonify({
        "message": f"{filename} uploaded successfully!"
    })


if __name__ == "__main__":
    app.run(debug=True)