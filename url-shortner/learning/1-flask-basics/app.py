from flask import Flask, render_template
import random

app = Flask(__name__)

quotes = [
    "The only way to do great work is to love what you do.",
    "It always seems impossible until it’s done.",
    "Success is not final, failure is not fatal: it is the courage to continue that counts.",
    "Don’t watch the clock; do what it does. Keep going.",
    "The future depends on what you do today.",
    "Believe you can and you’re halfway there.",
    "Great things are done by a series of small things brought together.",
    "Dream big and dare to fail.",
    "Your limitation—it’s only your imagination.",
    "Discipline is choosing between what you want now and what you want most."
]
@app.route("/")
def Home():
    return render_template("index.html", quote=random.choice(quotes))


@app.route("/changequote")
def Change():
    return render_template("index.html", quote=random.choice(quotes))