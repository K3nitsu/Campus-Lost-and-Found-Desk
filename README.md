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

## Repository structure

| Path | Purpose |
|---|---|
| `index.html` | GitHub Pages entry point |
| `web/` | Browser styles and JavaScript |
| `campus_desk/` | Shared Python logic, data structures, and browser and console interfaces |
| `data/` | Sample reports |
| `tests/` | Automated tests |
| `docs/` | Project documentation |

Run the optional console interface with `python -m campus_desk.cli --sample` from the repository root.

Run the tests with `python -m unittest -v`.
