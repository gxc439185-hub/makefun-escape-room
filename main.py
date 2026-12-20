# Escape the Study, draft 4: add a move counter for a speedrun feel
import os

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Escape the Study</title>
<style>
  body { font-family: sans-serif; background: #222; color: #eee; text-align: center; }
  button { margin: 6px; padding: 10px 18px; font-size: 16px; cursor: pointer; }
</style>
</head>
<body>
<h2>Escape the Study</h2>
<p id="t">You wake in a locked study. A desk, a bookshelf, a painting.</p>
<div id="b"></div>
<script>
const textEl = document.getElementById('t');
const btnEl = document.getElementById('b');
const state = { brassKey: false, code: false, silverKey: false, moves: 0 };
function show(txt, btns) {
  state.moves++;
  textEl.textContent = txt + ' (moves: ' + state.moves + ')';
  btnEl.innerHTML = '';
  for (const [label, fn] of btns) {
    const btn = document.createElement('button');
    btn.textContent = label;
    btn.onclick = fn;
    btnEl.appendChild(btn);
  }
}
function room() {
  show('A desk, a bookshelf, a painting. A locked door.', [
    ['Search desk', desk],
    ['Bookshelf', shelf],
    ['Painting', paint],
    ['Try door', door],
  ]);
}
function desk() {
  if (!state.brassKey) {
    state.brassKey = true;
    show('In the drawer: a brass key!', [['Back', room]]);
  } else {
    show('Empty drawer.', [['Back', room]]);
  }
}
function shelf() {
  state.code = true;
  show('A book falls open: the code is 1847.', [['Back', room]]);
}
function paint() {
  if (state.code) {
    state.silverKey = true;
    show('Behind the painting: a safe. You enter 1847. Inside, a silver key!', [['Back', room]]);
  } else {
    show('Behind the painting: a safe with a 4-digit lock.', [['Back', room]]);
  }
}
function door() {
  if (state.silverKey) show('The silver key turns. You escape into the dawn. YOU WIN!', []);
  else if (state.brassKey) show('The brass key does not fit the door.', [['Back', room]]);
  else show('Locked tight.', [['Back', room]]);
}
room();
</script>
</body>
</html>
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.html", "w", encoding="utf-8") as f:
        f.write(HTML)


if __name__ == "__main__":
    main()
