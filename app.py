from flask import Flask, jsonify, request
from dataclasses import asdict, dataclass
from typing import Dict
import os
import uuid

app = Flask(__name__)

@app.get('/health')
def health():
    instance = os.getenv("HOSTNAME", "unknown")
    return jsonify({"status": "ok 1", "instance": instance}), 200

def bad_request(message: str, status: int = 400):
    return jsonify({
        "error": message
    }), status

@dataclass
class Ticket:
    client_id: int
    subject: str
    priority: int
    description: str

tickets: Dict[int, Ticket] = {}

@app.post('/api/v1/tickets')
def register_ticket():
    if not request.is_json:
        return bad_request("Content-Type must be application/json")
    data = request.get_json(silent=True) or {}
    missing = [k for k in ("subject", "priority", "description") if k not in data]

    if missing:
        return bad_request("missing some fields")

    try:
        id = int(data["id"])
    except Exception:
        return bad_request("id should be integer")

    try:
        subject = str(data["subject"]).strip()
    except Exception:
        return bad_request("Subject field not be empty")

    try:
        priority = int(data["priority"])
    except Exception:
        return bad_request("priority should be integer")


    try:
        description = str(data["description"]).strip()
    except Exception:
        return bad_request("Description field not be empty")

    request_id = str(uuid.uuid4())
    instance = os.getenv("HOSTNAME", "unknown")
    ticket = Ticket(client_id=id, subject=subject, priority=priority, description=description)
    tickets[id] = ticket

    print("new ticket:  ", asdict(ticket))
    response = asdict(ticket)
    response["ID"] = request_id
    response["ID_balancer"] = instance

    return jsonify(response), 201

@app.get("/api/v1/tickets")
def get_all_tickets():
    return jsonify([asdict(s) for s in tickets.values()]), 200

@app.get('/api/v1/tickets/<int:ticket_id>')
def get_ticket_by_id(ticket_id: int):
    ticket = tickets.get(ticket_id)
    request_id = str(uuid.uuid4())
    instance = os.getenv("HOSTNAME", "unknown")

    response = asdict(ticket)
    response["ID"] = request_id
    response["ID_balancer"] = instance

    if not ticket:
        return bad_request("Ticket not exits", 404)

    return jsonify(response), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)