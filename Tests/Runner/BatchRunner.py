import importlib, os, json
from Tests.Core.JsonExporter import export_and_generate_pdf

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUITE_FILE = os.path.join(BASE_DIR, "suite.json")

def _execute(path):
    mod, fn = path.rsplit(".", 1)
    m = importlib.import_module(mod)
    return getattr(m, fn)()

def run_suite():
    with open(SUITE_FILE, "r", encoding="utf8") as f:
        paths = json.load(f)
    reports = [_execute(p) for p in paths]
    export_and_generate_pdf(BASE_DIR, reports)

if __name__ == "__main__":
    run_suite()