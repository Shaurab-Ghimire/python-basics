#backend module
"""Flask:Lightweight back-end web application framework written in Python"""
from flask import Flask ,render_template

app = Flask(__name__) #this is the object of the class flask

@app.route("/") #when the user request the function gets triggerd and return something to the browser
def home():
    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)

