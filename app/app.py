"""
Todo List basique - API Flask
Compatible Python 3.9 et Python 3.12.

L'application expose une petite API HTTP avec une interface web minimale
permettant d'ajouter, lister et supprimer des taches. La page d'accueil
affiche egalement la version de Python qui execute le container.
"""

import os
import sys
from datetime import datetime

from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

# Stockage en memoire (simple pour la demo).
# Chaque tache : {"id": int, "text": str, "done": bool, "created_at": str}
TODOS = []
NEXT_ID = 1


PAGE = """
<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <title>Todo List - Python {{ py_version }}</title>
  <style>
    body { font-family: -apple-system, system-ui, sans-serif; max-width: 640px;
           margin: 40px auto; padding: 0 16px; color: #1f2937; }
    h1 { margin-bottom: 4px; }
    .badge { display: inline-block; padding: 4px 10px; border-radius: 999px;
             background: #ecfeff; color: #0e7490; font-size: 13px;
             font-weight: 600; }
    form { display: flex; gap: 8px; margin: 24px 0; }
    input[type=text] { flex: 1; padding: 10px 12px; border: 1px solid #d1d5db;
                       border-radius: 6px; font-size: 15px; }
    button { padding: 10px 16px; border: 0; border-radius: 6px;
             background: #0e7490; color: white; cursor: pointer;
             font-size: 14px; }
    button.danger { background: #dc2626; padding: 6px 10px; font-size: 12px; }
    ul { list-style: none; padding: 0; }
    li { display: flex; justify-content: space-between; align-items: center;
         padding: 10px 0; border-bottom: 1px solid #e5e7eb; }
    .done { text-decoration: line-through; color: #9ca3af; }
    .empty { color: #6b7280; font-style: italic; }
  </style>
</head>
<body>
  <h1>Ma todo list</h1>
  <span class="badge">Container Python {{ py_version }}</span>

  <form method="post" action="/add">
    <input type="text" name="text" placeholder="Nouvelle tache..." required>
    <button type="submit">Ajouter</button>
  </form>

  {% if todos %}
  <ul>
    {% for t in todos %}
    <li>
      <span class="{{ 'done' if t.done else '' }}">
        #{{ t.id }} - {{ t.text }}
      </span>
      <span>
        <form method="post" action="/toggle/{{ t.id }}" style="display:inline">
          <button type="submit">{{ 'Annuler' if t.done else 'Fait' }}</button>
        </form>
        <form method="post" action="/delete/{{ t.id }}" style="display:inline">
          <button class="danger" type="submit">Supprimer</button>
        </form>
      </span>
    </li>
    {% endfor %}
  </ul>
  {% else %}
  <p class="empty">Aucune tache pour le moment.</p>
  {% endif %}
</body>
</html>
"""


def _python_version() -> str:
    return f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"


@app.route("/")
def index():
    return render_template_string(PAGE, todos=TODOS, py_version=_python_version())


@app.route("/add", methods=["POST"])
def add():
    global NEXT_ID
    text = (request.form.get("text") or "").strip()
    if text:
        TODOS.append({
            "id": NEXT_ID,
            "text": text,
            "done": False,
            "created_at": datetime.utcnow().isoformat() + "Z",
        })
        NEXT_ID += 1
    return ("", 303, {"Location": "/"})


@app.route("/toggle/<int:todo_id>", methods=["POST"])
def toggle(todo_id):
    for t in TODOS:
        if t["id"] == todo_id:
            t["done"] = not t["done"]
            break
    return ("", 303, {"Location": "/"})


@app.route("/delete/<int:todo_id>", methods=["POST"])
def delete(todo_id):
    global TODOS
    TODOS = [t for t in TODOS if t["id"] != todo_id]
    return ("", 303, {"Location": "/"})


# --- API JSON (pratique pour tester depuis curl) ---

@app.route("/api/todos", methods=["GET"])
def api_list():
    return jsonify({
        "python_version": _python_version(),
        "count": len(TODOS),
        "todos": TODOS,
    })


@app.route("/api/health", methods=["GET"])
def api_health():
    return jsonify({
        "status": "ok",
        "python_version": _python_version(),
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port, debug=False)
