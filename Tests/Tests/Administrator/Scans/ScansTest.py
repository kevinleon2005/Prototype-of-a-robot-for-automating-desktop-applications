import os

from Tests.Core.Screenshot import take_fullscreen_screenshot
from Tests.Core.ReportBuilder import create_report
from Tests.Core.Application import close_application

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def scan_duplicate_codes_ok_test():
    from Tests.Flows.Administrator.ScansFlow import flow_scan_duplicate_codes_ok
    (
        window,
        before,
        success
    ) = flow_scan_duplicate_codes_ok()
    try:
        after = take_fullscreen_screenshot(BASE_DIR, "after_scan_duplicate_codes_ok", window)
        return create_report(
            TestName="Iniciar Escaneo Duplicados OK",
            Url="Desktop/FlexoScanner",
            HttpMethod="UIAutomation",
            Input={},
            StatusCode=200,
            Output={},
            AllAssertionsPassed=success,
            Description=(
                "Debe permitir iniciar un escaneo de códigos duplicados de un sorteo específico."
            ),
            BeforeImagePath=before,
            AfterImagePath=after
        )
    finally:
        close_application(window)
        
def stop_scan_duplicate_codes_ok_test():
    from Tests.Flows.Administrator.ScansFlow import flow_stop_scan_duplicate_codes_ok
    (
        window,
        before,
        success
    ) = flow_stop_scan_duplicate_codes_ok()
    try:
        after = take_fullscreen_screenshot(BASE_DIR, "after_stop_scan_duplicate_codes_ok", window)
        return create_report(
            TestName="Detener Escaneo Duplicados OK",
            Url="Desktop/FlexoScanner/",
            HttpMethod="UIAutomation",
            Input={},
            StatusCode=200,
            Output={},
            AllAssertionsPassed=success,
            Description=(
                "Debe permitir detener un escaneo de códigos duplicados de un sorteo específico."
            ),
            BeforeImagePath=before,
            AfterImagePath=after
        )
    finally:
        close_application(window)