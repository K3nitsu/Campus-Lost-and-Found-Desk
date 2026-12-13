# Campus Lost and Found Desk Demo Guide

Target length: 13 minutes. Both partners should appear or speak. Screen-share the terminal and source during the recording. Replace the speaking assignments with the pair's actual roles.

## 0:00–2:30 Overview and data-structure mapping

**Partner 1** introduces the pair, the desk's purpose as a prototype for Marikina Polytechnic College, and the item fields. Show the menu and explain that a report is pending until staff processes it. A processed item becomes searchable and appears on the unclaimed list.

**Partner 2** explains the data flow: the queue controls intake order, the linked list tracks available items, and the stack stores claims in undo order. Point out that the directory retains both claimed and unclaimed records. The app uses Python's standard library and keeps records for the current session.

## 2:30–6:00 Source walkthrough

**Partner 1** opens `structures.py` at `FoundItem` and `ItemDirectory`. Trace one BST comparison and show where smaller and larger IDs go. Explain why in-order traversal yields ascending IDs. In `app.py`, show how `process_next` inserts the same record into the directory and unclaimed list.

**Partner 2** opens `ReportQueue`, `UnclaimedList`, and `ClaimStack`. Point out the queue's head and tail, the linked-list removal that bypasses a node, and the stack's single top pointer. In `app.py`, trace `claim` and `undo_claim`. Explain why undo returns the last successful claim and appends it to the available list.

## 6:00–11:30 Live walkthrough

| Time | Presenter | Terminal actions and talking points |
|---|---|---|
| 6:00–7:15 | Partner 2 | Run `python app.py --sample`. Enter **9** to preview #101 and **2** three times to process #101, #102, and #103. Explain that preview leaves the queue intact. |
| 7:15–8:45 | Partner 2 | Enter **3**. Claim #101 and #103 with **4**, then enter **3** to show only #102. Enter **5** and **3**. Show #103 restored while #101 remains claimed. |
| 8:45–10:15 | Partner 1 | Enter **6** with #103 and #999. Enter **7** for the in-order output. Enter **8** with #102, then **6** with #102 again to confirm deletion. |
| 10:15–11:30 | Both | Enter **2** to show an empty queue. Try claiming #101 again to show the validation message. Enter **5** twice to undo the remaining claim and then show the empty-stack message. |

## 11:30–13:00 Big-O and closing

**Partner 1** compares BST search with a linear scan of the same records. A root match is constant time. Average height is logarithmic for a random insertion order. In this demo the ascending IDs make a skewed tree, so a lookup may scan the whole height.

**Partner 2** covers constant-time linked queue and stack operations, constant-time append with a tail, and linear linked-list removal when the code must find the target. Clarify that the full claim action includes both BST search and linked-list removal. Show the test results if time allows.

Upload the recording, open the link in a signed-out window to confirm access, and paste it into the report before exporting the final PDF.
