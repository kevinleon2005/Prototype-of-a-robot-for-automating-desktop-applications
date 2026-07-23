import os
import json
from datetime import datetime
import subprocess
import shutil

def export_and_generate_pdf(base_dir, reports):

    REAL_SCREENSHOT_DIR = os.path.join(base_dir, "Tests", "Tests", "Reports", "screenshots")

    RUNNER = os.path.join(base_dir, "ReportRunner", "ReportRunner.csproj")
    FRX_PATH = os.path.join(base_dir, "Templates", "TestReport.frx")
    REPORTS_DIR = os.path.join(base_dir, "Reports")
    TMP_DIR = os.path.join(base_dir, ".tmp")

    os.makedirs(REPORTS_DIR, exist_ok=True)
    os.makedirs(TMP_DIR, exist_ok=True)

    payload = {
        "System": "Sistema Chance",
        "Environment": "Pruebas",
        "Ticket": "N/A",
        "Attempt": "1",
        "Tester": "Kevin Kaleth Leon Hernández",
        "Applicant": "Sosleny Paola Avila Bravo",
        "Data": [r.__dict__ for r in reports]  
    }

    json_path = os.path.join(TMP_DIR, "report_payload.json")
    with open(json_path, "w", encoding="utf8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    pdf_path = os.path.join(REPORTS_DIR, f"TestReport_{ts}.pdf")

    cmd = [
        "dotnet", "run", "-c", "Release",
        "--project", RUNNER,
        FRX_PATH, json_path, pdf_path
    ]

    subprocess.check_call(cmd)

    shutil.rmtree(REAL_SCREENSHOT_DIR, ignore_errors=True)

    return payload