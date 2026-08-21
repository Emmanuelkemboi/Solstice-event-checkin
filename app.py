from flask import Flask, render_template, redirect, url_for, request
import redis

app = Flask(__name__)

# Connect to the Redis-compatible Memurai server
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

# Test attendees
attendees = {
    "A001": {"name": "Brian Kiptoo", "status": "WAITING"},
    "A002": {"name": "Mercy Wanjiku", "status": "WAITING"},
    "A003": {"name": "Kevin Otieno", "status": "WAITING"}
}


# Home page
@app.route("/")
def home():
    return render_template("index.html", attendees=attendees)


# Check-in route
@app.route("/check-in/<attendee_id>", methods=["POST"])
def check_in(attendee_id):
    attendee = attendees.get(attendee_id)

    # Check whether attendee exists
    if attendee is None:
        return "Attendee not found", 404

    # Prevent duplicate scans
    if attendee["status"] != "WAITING":
        return redirect(url_for("home"))

    # Mark as pending while waiting for printer confirmation
    attendee["status"] = "PENDING"

    # Create print request
    print_request = {
        "attendee_id": attendee_id,
        "name": attendee["name"]
    }

    # Send print request to the message queue
    redis_client.rpush("print_queue", str(print_request))

    return redirect(url_for("home"))


# Webhook endpoint
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()

    attendee_id = data.get("attendee_id")
    status = data.get("status")

    attendee = attendees.get(attendee_id)

    # Check whether attendee exists
    if attendee is None:
        return {"message": "Attendee not found"}, 404

    # Only mark as checked in after printer confirmation
    if status == "completed":
        attendee["status"] = "CHECKED IN"

    return {"message": "Webhook received"}, 200


if __name__ == "__main__":
    app.run(debug=True)