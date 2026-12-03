from flask import Flask, render_template
import random

app = Flask(__name__)

quotes = {
    1:"The only way to do great work is to love what you do.",
    2:"It always seems impossible until it’s done.",
    3:"Success is not final, failure is not fatal: it is the courage to continue that counts.",
    4:"Don’t watch the clock; do what it does. Keep going.",
    5:"The future depends on what you do today.",
    6:"Believe you can and you’re halfway there.",
    7:"Great things are done by a series of small things brought together.",
    8:"Dream big and dare to fail.",
    9:"Your limitation—it’s only your imagination.",
    10:"Discipline is choosing between what you want now and what you want most."
}
@app.route("/")
def Home():
    print("hello")
    return render_template("index.html", quote=random.choice(list(quotes.values())))
    


@app.route("/changequote")
def Change():
    return render_template("index.html", quote=random.choice(list(quotes.values())))


@app.route("/quote")
def GetJson():
    return(quotes)

@app.route("/quote/<int:id>")
def Quote(id):
    return render_template("index.html",quote=(quotes[id] if quotes[id] is not None else 404))



if __name__=='__main__':
    app.run(debug=True)