from flask import Flask, render_template

app = Flask(__name__)

attendees = {
    "A001": {"name": "Brian Kiptoo", "status": "WAITING"},
    "A002": {"name": "Mercy Wanjiku", "status": "WAITING"},
    "A003": {"name": "Kevin Otieno", "status": "WAITING"}
}

@app.route("/")
def home():
    return render_template("index.html", attendees=attendees)

if __name__ == "__main__":
    app.run(debug=True) 
