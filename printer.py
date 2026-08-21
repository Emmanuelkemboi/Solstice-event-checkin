import redis
import requests
import ast
import time
import threading

# Connect to Memurai thatf we intsalleed
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)

WEBHOOK_URL = "http://127.0.0.1:5000/webhook"


def print_badge(print_request):
    attendee_id = print_request["attendee_id"]
    name = print_request["name"]

    # the  Different printing times simulate confirmations arriving
    # in a different order from the requests.
    delays = {
        "A001": 3,
        "A002": 5,
        "A003": 1
    }

    delay = delays.get(attendee_id, 2)

    print(f"Printing badge for {name} ({attendee_id})...")

    time.sleep(delay)

    print(f"Badge printed successfully for {name} ({attendee_id})")

    response = requests.post(
        WEBHOOK_URL,
        json={
            "attendee_id": attendee_id,
            "status": "completed"
        }
    )

    print(f"Webhook sent for {attendee_id}: {response.status_code}")


print("Badge printer is waiting for print requests...")

while True:
    item = redis_client.blpop("print_queue")

    print_request = ast.literal_eval(item[1])

    # Process each print request independentlyyyyyyyyyy
    thread = threading.Thread(
        target=print_badge,
        args=(print_request,)
    )

    thread.start()