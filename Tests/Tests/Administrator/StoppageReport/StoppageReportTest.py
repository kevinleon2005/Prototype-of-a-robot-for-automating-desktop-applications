import os

from Tests.Core.Screenshot import take_fullscreen_screenshot
from Tests.Core.ReportBuilder import create_report
from Tests.Core.Application import close_application

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def download_report_machine_stoppages_ok_test():
    from Tests.Flows.Administrator.StoppageReportFlow import flow_download_report_machine_stoppages_ok
    (
        window,
        before,
        success
    ) = flow_download_report_machine_stoppages_ok()
    try:
        after = take_fullscreen_screenshot(BASE_DIR, "after_download_report_machine_stoppages_ok", window)
        return create_report(
            TestName="Descargar Reporte Paradas Máquina OK",
            Url="Desktop/FlexoScanner",
            HttpMethod="UIAutomation",
            Input={},
            StatusCode=200,
            Output={},
            AllAssertionsPassed=success,
            Description=(
                "Debe permitir descargar las paradas de máquina en un reporte .xlxs."
            ),
            BeforeImagePath=before,
            AfterImagePath=after
        )
    finally:
        close_application(window)