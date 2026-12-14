const element = id => document.getElementById(id);
const dialog = document.querySelector("dialog");
const search = document.querySelector("#lookup input");
const filter = element("filter");
let update;

function node(tag, content, className = "") {
  const result = document.createElement(tag);
  result.textContent = content;
  result.className = className;
  return result;
}

function row(item, pending) {
  const line = node("div", "", "row");
  const info = node("div", "", "info");
  info.append(node("strong", item.name), node("span", item.location));
  line.append(node("span", "#" + item.item_id, "number"), info);
  if (pending) return line;
  if (item.claimed) {
    line.append(node("span", "Claimed", "tag"));
  } else {
    const claim = node("button", "Claim", "action");
    claim.onclick = () => refresh("claim", item.item_id);
    const remove = node("button", "×");
    remove.setAttribute("aria-label", "Delete " + item.name);
    remove.onclick = () => {
      if (confirm("Delete unclaimed record #" + item.item_id + "?")) refresh("delete", item.item_id);
    };
    line.append(claim, remove);
  }
  return line;
}

// Match rows across renders so unchanged records stay still.
function snapshot() {
  return new Map([...document.querySelectorAll("#next,#count,.row")].map(el => {
    const key = el.id || el.parentElement.id + el.querySelector(".number").textContent;
    return [key, {el, text: el.textContent, top: el.offsetTop}];
  }));
}

function animateChanges(before) {
  const timing = {duration: 350, easing: "cubic-bezier(.2,.8,.2,1)"};
  for (const [key, current] of snapshot()) {
    const old = before.get(key);
    if (!old || current.text !== old.text) {
      current.el.animate([
        {opacity: .35, transform: "translateY(9px)"},
        {opacity: 1, transform: "translateY(0)"}
      ], timing);
    } else if (old.top !== current.top && Math.abs(old.top - current.top) < 150) {
      current.el.animate([
        {transform: "translateY(" + (old.top - current.top) + "px)"},
        {transform: "translateY(0)"}
      ], timing);
    }
  }
}

function refresh(action = "", id = 0, name = "", location = "") {
  if (!update) return;
  if (action) {
    search.value = "";
    filter.value = "All items";
  }
  const state = JSON.parse(update(action, id, name, location, filter.value, search.value));
  const before = matchMedia("(prefers-reduced-motion: no-preference)").matches && snapshot();
  const [first, ...waiting] = state.queue;
  element("count").textContent = state.queue.length;
  element("process").disabled = !first;
  element("undo").disabled = !state.undo;
  const next = element("next");
  next.replaceChildren();
  if (first) {
    next.append(node("span", "Next up  /  #" + first.item_id, "tag"),
      node("h3", first.name), node("span", first.location));
  } else next.textContent = "All reports processed.";
  element("waiting").replaceChildren(...waiting.map(item => row(item, true)));
  const items = element("items");
  items.replaceChildren(...state.items.map(item => row(item, false)));
  if (!state.items.length) {
    const filtered = search.value || filter.value !== "All items";
    const empty = node("div", "", "empty");
    empty.append(node("strong", filtered ? "No matching items" : "No processed items yet"),
      filtered ? "Try another ID or status." : "Process the next report to add it to the directory.");
    items.append(empty);
  }
  if (before) animateChanges(before);
  element("message").textContent = state.message || "Python ready";
}

element("add").onclick = () => dialog.showModal();
element("close").onclick = () => dialog.close();
element("report").onsubmit = event => {
  event.preventDefault();
  const form = event.target;
  const data = new FormData(form);
  const name = data.get("item").trim();
  const location = data.get("location").trim();
  if (!name || !location) return alert("Enter an item name and location.");
  refresh("report", 0, name, location);
  form.reset();
  dialog.close();
};
element("process").onclick = () => refresh("process");
element("undo").onclick = () => refresh("undo");
filter.onchange = () => refresh();
element("lookup").onsubmit = event => {
  event.preventDefault();
  refresh();
};
search.oninput = () => { if (search.validity.valid) refresh(); };

async function start() {
  const python = await loadPyodide();
  python.FS.mkdir("campus_desk");
  python.FS.mkdir("data");
  const files = [
    "campus_desk/__init__.py",
    "campus_desk/structures.py",
    "campus_desk/desk.py",
    "campus_desk/samples.py",
    "campus_desk/browser.py",
    "data/sample_reports.csv",
  ];
  await Promise.all(files.map(async file => {
    const response = await fetch(file);
    if (!response.ok) throw new Error(file);
    python.FS.writeFile(file, await response.text());
  }));
  python.runPython("from campus_desk.browser import update");
  update = python.globals.get("update");
  refresh();
  element("add").disabled = false;
}
start().catch(error => {
  console.error(error);
  element("next").textContent = "Python could not start. Check your connection and reload.";
  element("message").textContent = "Loading failed";
});
