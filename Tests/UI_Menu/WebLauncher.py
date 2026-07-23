
THIS_DIR = os.path.dirname(os.path.abspath(__file__))   # .../Tests/UIMenu
TESTS_DIR = os.path.dirname(THIS_DIR)                   # .../Tests
if TESTS_DIR not in sys.path:
    sys.path.insert(0, TESTS_DIR)

from flask import Flask, render_template_string, request
import importlib, os
from Core.JsonExporter import export_and_generate_docx
from Core.TestRegistry import TESTS

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app = Flask(__name__)

def _exec(path):
    mod, fn = path.rsplit(".", 1)
    m = importlib.import_module(mod)
    return getattr(m, fn)()

HTML = """
<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Sistema Chance • Web Tester</title>
<style>
body { background:#202020;color:#f2f2f2;font-family:Segoe UI;padding:30px}
.card{background:#262626;padding:20px;border-radius:8px;margin-bottom:16px}
h2{margin:0 0 16px 0}
button{padding:10px 16px;border:0;border-radius:6px;background:#0B5FFF;color:white;cursor:pointer}
label{display:block;margin:8px 0}
</style>
</head>
<body>
  <div class="card">
    <h2>Selecciona pruebas</h2>
    <form method="post">
      {% for area, items in tests.items() %}
        <h3>{{area}}</h3>
        {% for name, path in items %}
          <label><input type="checkbox" name="test" value="{{path}}"> {{name}}</label>
        {% endfor %}
      {% endfor %}
      <button>Ejecutar selección</button>
    </form>
    <p>{{msg}}</p>
  </div>
</body>
</html>
"""

@app.route("/", methods=["GET","POST"])
def index():
    msg = ""
    if request.method == "POST":
        selected = request.form.getlist("test")
        if not selected:
            msg = "Seleccione al menos una prueba."
        else:
            reports = [_exec(p) for p in selected]
            export_and_generate_docx(BASE_DIR, reports)
            msg = "Reporte generado."
    return render_template_string(HTML, tests=TESTS, msg=msg)

if __name__ == "__main__":
    app.run(port=5000, debug=True)