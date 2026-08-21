from flask import Flask, render_template, redirect, url_for
import fakeredis
app = Flask(__name__)

redis_client = fakeredis.FakeRedis()

attendees = {
    "A001": {"name": "Brian Kiptoo", "status": "WAITING"},
    "A002": {"name": "Mercy Wanjiku", "status": "WAITING"},
    "A003": {"name": "Kevin Otieno", "status": "WAITING"}
}

@app.route("/")
def home():
    return render_template("index.html", attendees=attendees)




@app.route("/check-in/<attendee_id>", methods=["POST"])
def check_in(attendee_id):
    attendee = attendees.get(attendee_id)

    if attendee is None:
        return "Attendee not found", 404

    if attendee["status"] != "WAITING":
        return redirect(url_for("home"))

    attendee["status"] = "PENDING"

    print_request = {
        "attendee_id": attendee_id,
        "name": attendee["name"]
    }

    redis_client.rpush("print_queue", str(print_request))

    return redirect(url_for("home"))





if __name__ == "__main__":
    app.run(debug=True) 
