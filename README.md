# Campus Lost and Found Desk

A Python web and console prototype for Marikina Polytechnic College. It supports a campus desk that receives found-item reports, reviews them in order, and tracks claims. Data is held in memory and resets when the app closes.

## Run the web app

Run `python -m http.server 8000` from the repository folder and visit http://localhost:8000/. The browser downloads Pyodide to run the Python desk logic. Each page starts with three sample reports. Refreshing resets changes, and records are local to each tab.

For GitHub Pages, select **Settings → Pages → Deploy from a branch → main → /(root)** and save.

## Run the console app

Use Python 3.10 or newer. No packages or database are required. From the repository folder, run:

```sh
python app.py
```

To start with the three rows in `sample_reports.csv` already in the report queue, run:

```sh
python app.py --sample
```

Use `python3` in place of `python` if that is the command on your system. Enter `?` at any time to reprint the menu.

## Try the sample workflow

1. Use option **9** to preview report #101, then **2** three times to process the three reports in order.
2. Use **3** to see the unclaimed list. Use **4** with ID **101**, then use **4** again with **103**.
3. Use **5** once. #103 is restored at the end of the unclaimed list. #101 remains claimed.
4. Use **6** to look up #103 and #999, then **7** to display the sorted directory.
5. Use **8** with #102 to remove that unclaimed record. Use **2** to see the empty-queue message.
6. Use **5** twice to undo the remaining claim and see the empty-stack message. Use **0** to exit.

## Source files

| File | Contents |
|---|---|
| `app.py` | Menu, input validation, and the desk operations that keep the structures in sync |
| `structures.py` | Found-item ADT, linked FIFO queue, linked LIFO stack, singly linked unclaimed list, and iterative BST |
| `sample_reports.csv` | Three fictional reports for testing and demonstration |
| `test_app.py` | Console and structure tests, including the template's five cases |

Run all tests using `python -m unittest -v`.

## Animated walkthrough

- [10-minute MP4](docs/demo/campus-lost-and-found.mp4) with an intro, an outro, subtitles, soft instrumental music, and output captured from the console app.
- [Timed voice-over script](docs/demo/voice-over%20script.md) for one presenter. Record your narration over the music.
