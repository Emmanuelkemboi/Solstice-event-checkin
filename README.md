# Solstice Events  Asynchronous Event Check-In System

A simple event check-in kiosk simulation for **Solstice Events Co.**
designed by EMMANUEL KEMBOI ...I DID MY BEST THOUGH 

This project demonstrates the architectural pivot from a **synchronous badge-printing system** to an **asynchronous event-driven system** using a message queue and webhook.

---

## Project Overview

Solstice Events Co. is running a multi-day technology conference.

Staff use a kiosk to scan attendee QR codes and print conference badges.

The original system used a synchronous printer API:

```text
QR Scan
   ↓
Kiosk
   ↓
Printer API
   ↓
Wait for printing
   ↓
Checked In
```

The badge-printer vendor has deprecated this synchronous API.

The new system therefore uses an asynchronous architecture:

```text
QR Scan
   ↓
Kiosk
   ↓
PENDING
   ↓
Message Queue
   ↓
Badge Printer
   ↓
Webhook
   ↓
CHECKED IN
```

The attendee remains **PENDING** until the printer confirms that the badge has actually been printed.

---

## Assignment Requirements

The system must:

- Use an asynchronous model.
- Publish badge-print requests to a message queue.
- Receive printer completion through a webhook.
- Show `PENDING` while the badge is being printed.
- Show `CHECKED IN` only after successful printer confirmation.
- Support at least three test attendees.
- Prevent duplicate badge printing.
- Correctly handle confirmations that arrive out of order.

---

## Technologies Used

- Python
- Flask
- Redis-compatible Memurai
- HTML
- JavaScript
- Requests
- Git
- GitHub

---

## Project Structure

```text
solstice-event-checkin/
│
├── app.py
├── printer.py
├── requirements.txt
├── README.md
│
└── templates/
    └── index.html
```

---

# Main Files

## `app.py`

The main Flask application.

It handles:

- The kiosk interface.
- Attendee information.
- QR/check-in requests.
- Duplicate-scan protection.
- Pending check-in status.
- Publishing print requests to the message queue.
- Receiving printer webhooks.
- Updating attendees after successful printing.

---

## `printer.py`

A simulation of the badge-printer vendor.

It:

1. Reads print requests from the message queue.
2. Simulates badge printing.
3. Sends a webhook to the Flask application after printing succeeds.

---

## `templates/index.html`

Contains the kiosk interface used by event staff.

It displays:

- Attendee names.
- Attendee IDs.
- Current check-in status.
- Scan/check-in buttons.

---

## `requirements.txt`

Contains the Python packages required by the project.

---

# Asynchronous Architecture

The system uses the following flow:

```text
                    KIOSK
                      │
                      │ QR Scan
                      ▼
              ┌───────────────┐
              │    Flask      │
              │    app.py     │
              └───────┬───────┘
                      │
                      │ Print Request
                      ▼
              ┌───────────────┐
              │    Memurai    │
              │ Message Queue │
              └───────┬───────┘
                      │
                      │ Print Request
                      ▼
              ┌───────────────┐
              │    Printer    │
              │  printer.py   │
              └───────┬───────┘
                      │
                      │ Printing Complete
                      ▼
              ┌───────────────┐
              │    Webhook    │
              │ POST /webhook │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │     Flask     │
              │  CHECKED IN   │
              └───────────────┘
```

---

# Check-In States

An attendee moves through the following states:

```text
WAITING
   ↓
PENDING
   ↓
CHECKED IN
```

### WAITING

The attendee has not yet been checked in.

### PENDING

The kiosk has sent a print request, but the printer has not yet confirmed completion.

### CHECKED IN

The printer has confirmed that the badge was successfully printed.

---

# Duplicate Scan Protection

The system prevents an attendee from receiving a second badge.

Before sending a print request, the application checks the attendee's status.

A print request is only created when:

```text
status = WAITING
```

Therefore:

```text
First Scan
    ↓
WAITING
    ↓
PENDING
    ↓
Print Badge
    ↓
CHECKED IN
```

If the attendee is scanned again:

```text
CHECKED IN
    ↓
Scan Again
    ↓
No new print request
```

This prevents duplicate badge printing.

---

# Test Attendees

The project includes three test attendees:

| Attendee | ID |
|---|---|
| Brian Kiptoo | A001 |
| Mercy Wanjiku | A002 |
| Kevin Otieno | A003 |

---

# Testing

## Test 1 — Normal Check-In

1. Start the Flask application.
2. Start the simulated printer.
3. Open the kiosk.
4. Scan an attendee.
5. Confirm that the attendee becomes `PENDING`.
6. Wait for the printer simulation.
7. Confirm that the attendee becomes `CHECKED IN`.

Expected flow:

```text
WAITING
   ↓
PENDING
   ↓
CHECKED IN
```

---

## Test 2 — Three Attendees

Test the following attendees:

```text
A001 — Brian Kiptoo
A002 — Mercy Wanjiku
A003 — Kevin Otieno
```

All three should successfully move from:

```text
WAITING → PENDING → CHECKED IN
```

---

## Test 3 — Duplicate Scan

Scan an attendee who is already checked in.

Expected result:

```text
No second print request
```

The attendee remains:

```text
CHECKED IN
```

---

## Tes 4 — Out-of-Order Confirmations
The system was tested with three print requests being processed concurrently.

The requests were:

A001 — Brian Kiptoo
A002 — Mercy Wanjiku
A003 — Kevin Otieno

The simulated printer used different processing times, causing confirmations to arrive in a different order.

Each webhook included the attendee ID, allowing the application to update the correct attendee regardless of confirmation order.

All three attendees were successfully marked as CHECKED IN.

---

# Running the Project

## 1. Clone the Repository

```powershell
git clone https://github.com/Emmanuelkemboi/Solstice-event-checkin.git
```

Move into the project:

```powershell
cd Solstice-event-checkin
```

---

## 2. Create a Virtual Environment

```powershell
python -m venv venv
```

---

## 3. Activate the Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

---

## 4. Install Dependencies

```powershell
pip install -r requirements.txt
```

---

# Memurai Setup

This project uses **Memurai**, a Redis-compatible server for Windows.

Memurai provides the shared message queue used by the kiosk application and the simulated printer.

The queue is named:

```text
print_queue
```

Make sure the Memurai Windows service is running before starting the application.

---

# Start the Application

Open the first terminal:

```powershell
python app.py
```

The Flask application will run at:

```text
http://127.0.0.1:5000
```

Open that address in a browser.

---

# Start the Simulated Printer

Open a second terminal.

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Then run:

```powershell
python printer.py
```

The printer will wait for print requests from the message queue.

---

# Example Flow

When Brian Kiptoo scans his QR code:

```text
Brian Kiptoo
A001
   ↓
PENDING
   ↓
Print request added to queue
   ↓
Printer receives request
   ↓
Badge printed
   ↓
Webhook sent
   ↓
CHECKED IN
```

---

# Message Queue

The project uses **Memurai**, a Redis-compatible server for Windows.

The queue is named:

```text
print_queue
```

The Flask application publishes print requests to this queue.

The simulated printer consumes requests from the same queue.

The queue allows the kiosk to send a print request without waiting for the printer to finish immediately.

---

# Webhook

The Flask application exposes:

```text
POST /webhook
```

The simulated printer sends a confirmation after successfully processing a print request.

Example webhook data:

```json
{
    "attendee_id": "A001",
    "status": "completed"
}
```

The application uses the attendee ID to identify the correct attendee.

After receiving a successful confirmation, the application changes the attendee's status to:

```text
CHECKED IN
```

---

# Why the New System Is Better

The original synchronous design required the kiosk to wait for the printer:

```text
Kiosk → Printer
          ↓
        WAIT
          ↓
       Response
```

The new design does not require the kiosk to wait for the printer:

```text
Kiosk → Message Queue
             ↓
          Printer
             ↓
          Webhook
             ↓
           Kiosk
```

This makes the system asynchronous and allows the kiosk to represent the print operation as `PENDING` until confirmation is received.

The new design also separates:

- Sending a print request.
- Processing the print request.
- Confirming that printing has completed.
- Updating the attendee's check-in status.

---

# Current Limitations

This project is a learning simulation and is not intended for production use.

Current limitations include:

- Attendee data is stored in memory.
- No database is used.
- The printer is simulated.
- Memurai is used locally.
- Webhook authentication is not implemented.
- There is no production message retry system.
- The Flask development server is used.

---

# Future Improvements

Possible improvements include:

- Add a database.
- Add webhook authentication.
- Add message retry handling.
- Add persistent attendee records.
- Add logging and monitoring.
- Add a real badge printer integration.
- Deploy the application to the cloud.
- Add automated tests.

---

# Project Status

**Asynchronous Check-In Prototype**

The project demonstrates:

```text
QR Check-In
     ↓
Pending State
     ↓
Message Queue
     ↓
Asynchronous Printer
     ↓
Webhook Confirmation
     ↓
Checked In
```

It also demonstrates:

- Three test attendees.
- Duplicate-scan protection.
- Asynchronous print processing.
- Webhook confirmation.
- Pending check-in status.

---

# Author

**Emmanuel Kemboi**

GitHub:

https://github.com/Emmanuelkemboi

---

# License

This project was created for educational and simulation purposes.