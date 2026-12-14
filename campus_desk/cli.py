"""Run with python -m campus_desk.cli, or python -m campus_desk.cli --sample to queue sample reports."""

from __future__ import annotations

import argparse
from collections.abc import Iterable

from .desk import LostAndFoundDesk
from .samples import load_samples
from .structures import FoundItem


MENU = """Campus Lost and Found Desk
Found item intake and claims
1. Report a found item
2. Process the next report
3. View unclaimed items
4. Mark an item as claimed
5. Undo the last claim
6. Search for an item by ID
7. Show all processed items by ID
8. Delete an unclaimed record
9. Preview the next report
0. Exit"""


def describe(item: FoundItem) -> str:
    status = "Claimed" if item.claimed else "Unclaimed"
    return f"#{item.item_id} | {item.name} | {item.location} | {status}"


def show_items(items: Iterable[FoundItem], empty_message: str) -> None:
    any_items = False
    for item in items:
        print(describe(item))
        any_items = True
    if not any_items:
        print(empty_message)


def read_id() -> int:
    try:
        item_id = int(input("Item ID: "))
    except ValueError:
        raise ValueError("Enter a positive whole-number item ID.") from None
    if item_id < 1:
        raise ValueError("Enter a positive whole-number item ID.")
    return item_id


def run_menu(desk: LostAndFoundDesk) -> None:
    print(MENU)
    while True:
        try:
            choice = input("\nChoose an option (? for menu): ").strip()
            if choice == "0":
                print("Desk closed.")
                return
            if choice == "?":
                print(MENU)
            elif choice == "1":
                item = desk.report(input("Item name: "), input("Found location: "))
                print(f"Report queued: #{item.item_id} | {item.name}")
            elif choice == "2":
                item = desk.process_next()
                print(f"Report processed: {describe(item)}" if item else "No pending reports.")
            elif choice == "3":
                print("Unclaimed items")
                show_items(desk.unclaimed, "No unclaimed items.")
            elif choice == "4":
                print(f"Claim recorded: {describe(desk.claim(read_id()))}")
            elif choice == "5":
                latest = desk.claims.peek()
                if latest is None:
                    print("No claims to undo.")
                else:
                    desk.undo_claim()
                    print(f"Claim undone: {describe(latest)}")
            elif choice == "6":
                print(describe(desk.find(read_id())))
            elif choice == "7":
                print("Processed items by ID")
                show_items(desk.directory.in_order(), "No processed items.")
            elif choice == "8":
                item_id = read_id()
                desk.delete(item_id)
                print(f"Deleted item #{item_id}.")
            elif choice == "9":
                item = desk.reports.front()
                if item is None:
                    print("No pending reports.")
                else:
                    print(f"Next report: #{item.item_id} | {item.name} | {item.location}")
            else:
                print("Choose 0–9, or ? to show the menu.")
        except ValueError as error:
            print(error)
        except (EOFError, KeyboardInterrupt):
            print("\nDesk closed.")
            return


def main() -> None:
    parser = argparse.ArgumentParser(description="Campus Lost and Found Desk")
    parser.add_argument("--sample", action="store_true", help="queue the three sample reports")
    args = parser.parse_args()
    desk = LostAndFoundDesk()
    if args.sample:
        load_samples(desk)
        print("Three sample reports queued.")
    run_menu(desk)


if __name__ == "__main__":
    main()
