# Campus Lost and Found Desk

[Open the web demo](https://k3nitsu.github.io/Campus-Lost-and-Found-Desk/)

A Python web app for campus lost-and-found desks. Review reports in arrival order, search by ID, record pickups, and undo the latest claim. Pyodide runs Python in the browser. Each tab has its own temporary data.

## Try the demo

1. Wait for the spinner to clear. Select **Process next** three times to add the sample reports to the directory.
2. Select **Claim** beside the umbrella and then the water bottle. Filter by **Unclaimed** to see the ID holder.
3. Select **Undo claim** to restore the bottle. Search for **103** to check its status.
4. Clear the search. Select **×** beside the ID holder and confirm deletion. Search for **102** to verify the result.
5. Select **Report an item**, enter a name and location, then choose **Add to queue**. Process the new report.
6. **Refresh demo** asks for confirmation before restoring the three sample reports. A normal browser reload also clears changes.

## Run locally

Run `python -m http.server 8000` from the repository folder and open http://localhost:8000/. Internet access is needed to download Pyodide.

## Source files

| File | Contents |
|---|---|
| `index.html`, `desk.css`, `desk.js` | Responsive interface, animations, and browser controls |
| `web.py` | Python commands, filtering, and directory results for the web app |
| `app.py` | Menu, input validation, and the desk operations that keep the structures in sync |
| `structures.py` | Found-item ADT, linked FIFO queue, linked LIFO stack, singly linked unclaimed list, and iterative BST |
| `sample_reports.csv` | Three fictional reports for testing and demonstration |
| `test_app.py` | Console and structure tests, including the template's five cases |

Run all tests using `python -m unittest -v`.

## Animated walkthrough

- [Watch the 10-minute walkthrough](https://k3nitsu.github.io/Campus-Lost-and-Found-Desk/docs/demo/campus-lost-and-found.mp4?v=98f1141) or [download the MP4](https://raw.githubusercontent.com/K3nitsu/Campus-Lost-and-Found-Desk/main/docs/demo/campus-lost-and-found.mp4) (12.9 MB). The video includes animated diagrams, subtitles, background music, and a web app demonstration starting at 4:00.
- [Timed voice-over script](docs/demo/voice-over%20script.md) for one presenter. Record your narration over the music.
