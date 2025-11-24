# -*- coding: utf-8 -*-
"""
Created on Sun Nov 16 14:32:14 2025

@author: Vani Soni
"""

from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# Load rules from JSON file
with open("rules.json", "r") as f:
    print("File content:", f.read())  # ADD THIS
    f.seek(0)  # reset pointer
    RULES = json.load(f)


def match_issue(message):
    message = message.lower()
    for issue in RULES:
        for keyword in issue["keywords"]:
            if keyword in message:
                return issue
    return None

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get_response", methods=["POST"])
def get_response():
    user_msg = request.json.get("message", "")

    issue = match_issue(user_msg)

    if issue:
        return jsonify({
            "response": issue["solution"],
            "escalate": issue["escalate"]
        })
    else:
        return jsonify({
            "response": "I'm sorry, I couldn't identify the issue. Forwarding your query to a human support agent.",
            "escalate": True
        })

if __name__ == "__main__":
    app.run(debug=True)
