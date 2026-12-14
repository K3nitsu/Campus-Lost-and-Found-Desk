"""Browser commands for the Campus Lost and Found Desk."""
import csv
import json
from dataclasses import asdict

from app import LostAndFoundDesk

desk = LostAndFoundDesk()
with open("sample_reports.csv", encoding="utf-8") as sample:
    for row in csv.DictReader(sample):
        desk.report(row["name"], row["location"])


def command(action, item_id, name, location):
    if action == "report":
        item = desk.report(name, location)
        return f"Queued #{item.item_id}"
    if action == "process":
        item = desk.process_next()
        return f"Processed #{item.item_id}" if item else "No pending reports"
    if action == "claim":
        desk.claim(item_id)
        return f"Claimed #{item_id}"
    if action == "undo":
        item = desk.undo_claim()
        return f"Restored #{item.item_id}" if item else "No claims to undo"
    if action == "delete":
        desk.delete(item_id)
        return f"Deleted #{item_id}"
    return ""


def update(action, item_id, name, location, status, search):
    message = command(action, item_id, name, location)
    if search:
        match = desk.directory.search(int(search))
        items = [match] if match else []
    elif status == "Unclaimed":
        items = desk.unclaimed
    else:
        items = desk.directory.in_order()
    return json.dumps({
        "queue": [asdict(item) for item in desk.reports],
        "items": [asdict(item) for item in items
                  if status == "All items" or item.claimed == (status == "Claimed")],
        "undo": desk.claims.peek() is not None,
        "message": message,
    })
