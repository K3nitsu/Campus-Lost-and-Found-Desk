"""Verify the required behaviors through the console and data-structure APIs."""

import subprocess
import sys
import unittest
from pathlib import Path

from campus_desk.desk import LostAndFoundDesk
from campus_desk.structures import FoundItem, ItemDirectory, ReportQueue

PROJECT = Path(__file__).resolve().parents[1]


def run_console(*commands: str) -> str:
    result = subprocess.run(
        [sys.executable, "-m", "campus_desk.cli", "--sample"],
        cwd=PROJECT,
        input="\n".join((*commands, "0", "")),
        text=True,
        capture_output=True,
        check=True,
        timeout=10,
    )
    return result.stdout


class ConsoleTests(unittest.TestCase):
    def test_tc01_reports_processed_fifo(self):
        output = run_console("9", "2", "2", "2")
        self.assertIn("Next report: #101 | Umbrella", output)
        expected = ["#101 | Umbrella", "#102 | ID Holder", "#103 | Water Bottle"]
        processed = output.split("Report processed: ")[1:]
        self.assertEqual(len(processed), len(expected))
        for entry, item in zip(processed, expected):
            self.assertTrue(entry.startswith(item), entry)

    def test_tc02_undo_last_claim_first(self):
        output = run_console("2", "2", "2", "4", "101", "4", "103", "5", "6", "101")
        self.assertIn("Claim undone: #103 | Water Bottle | Computer Lab | Unclaimed", output)
        self.assertGreaterEqual(output.count("#101 | Umbrella | Main Gate | Claimed"), 2)

    def test_tc03_linked_list_add_and_remove(self):
        output = run_console("2", "3", "4", "101", "3")
        self.assertIn("Unclaimed items\n#101 | Umbrella", output)
        self.assertIn("Unclaimed items\nNo unclaimed items.", output)

    def test_tc04_bst_search_sort_and_delete(self):
        output = run_console("2", "2", "2", "6", "102", "6", "999", "7", "8", "102", "6", "102", "3")
        self.assertIn("Item ID: #102 | ID Holder | Library | Unclaimed", output)
        self.assertIn("Item #999 not found.", output)
        directory = output.split("Processed items by ID\n")[1].split("\n\n")[0]
        self.assertEqual([row[:4] for row in directory.splitlines()], ["#101", "#102", "#103"])
        self.assertIn("Deleted item #102.", output)
        self.assertIn("Item #102 not found.", output)
        self.assertNotIn("#102", output.split("Unclaimed items\n")[-1])

    def test_tc05_empty_structures(self):
        output = run_console("2", "2", "2", "2", "9", "5")
        self.assertEqual(output.count("No pending reports."), 2)
        self.assertIn("No claims to undo.", output)

    def test_tc06_invalid_and_repeated_claim(self):
        output = run_console("2", "4", "abc", "4", "101", "4", "101", "8", "101", "5", "5")
        self.assertIn("Enter a positive whole-number item ID.", output)
        self.assertIn("Item #101 is already claimed.", output)
        self.assertIn("Undo the item's claim before deleting its record.", output)
        self.assertEqual(output.count("Claim undone:"), 1)
        self.assertIn("No claims to undo.", output)


class StructureTests(unittest.TestCase):
    def test_queue_accepts_new_report_after_drain(self):
        queue = ReportQueue()
        first, second = FoundItem(1, "A", "Gate"), FoundItem(2, "B", "Library")
        queue.enqueue(first)
        self.assertIs(queue.dequeue(), first)
        self.assertIsNone(queue.dequeue())
        queue.enqueue(second)
        self.assertIs(queue.front(), second)

    def test_bst_delete_leaf_one_child_and_two_children(self):
        directory = ItemDirectory()
        for item_id in (50, 25, 75, 60, 90, 65):
            directory.insert(FoundItem(item_id, "Sample", "Campus"))
        for item_id, expected in (
            (25, [50, 60, 65, 75, 90]),
            (60, [50, 65, 75, 90]),
            (75, [50, 65, 90]),
            (50, [65, 90]),
        ):
            self.assertTrue(directory.delete(item_id))
            self.assertIsNone(directory.search(item_id))
            self.assertEqual([item.item_id for item in directory.in_order()], expected)
        self.assertFalse(directory.delete(999))

    def test_linked_list_tail_can_be_removed_and_reused(self):
        desk = LostAndFoundDesk()
        first = desk.report("Bag", "Gate")
        second = desk.report("Bottle", "Library")
        desk.process_next()
        desk.process_next()
        desk.claim(second.item_id)
        self.assertEqual(list(desk.unclaimed), [first])
        desk.undo_claim()
        self.assertEqual(list(desk.unclaimed), [first, second])
        desk.delete(second.item_id)
        self.assertEqual(list(desk.unclaimed), [first])


if __name__ == "__main__":
    unittest.main()
