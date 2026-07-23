import os

from Tests.Core.Screenshot import take_fullscreen_screenshot
from Tests.Core.ReportBuilder import create_report
from Tests.Core.Application import close_application

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_log_ok_test():
    from Tests.Flows.Administrator.LogsFlow import flow_load_log_ok
    (
        window,
        before,
        success
    ) = flow_load_log_ok()
    try:
        after = take_fullscreen_screenshot(BASE_DIR, "after_load_log_ok", window)
        return create_report(
            TestName="Cargar Log OK",
            Url="Desktop/FlexoScanner/CargarLogs",
            HttpMethod="UIAutomation",
            Input={},
            StatusCode=200,
            Output={},
            AllAssertionsPassed=success,
            Description=(
                "Debe permitir cargar un log que contiene la información requerida en un archivo .csv."
            ),
            BeforeImagePath=before,
            AfterImagePath=after
        )
    finally:
        close_application(window)

def load_log_error_test():
    from Tests.Flows.Administrator.LogsFlow import flow_load_log_error
    (
        window,
        before,
        success
    ) = flow_load_log_error()
    try:
        after = take_fullscreen_screenshot(BASE_DIR, "after_load_log_error", window)
        return create_report(
            TestName="Cargar Log Error",
            Url="Desktop/FlexoScanner/CargarLogs",
            HttpMethod="UIAutomation",
            Input={},
            StatusCode=200,
            Output={},
            AllAssertionsPassed=success,
            Description=(
                "No debe permitir cargar un log de un archivo .csv si ya se insertó ese archivo con anterioridad."
            ),
            BeforeImagePath=before,
            AfterImagePath=after
        )
    finally:
        close_application(window)

def anular_log_loaded_ok_test():
    from Tests.Flows.Administrator.LogsFlow import flow_anular_log_loaded_ok
    (
        window,
        before,
        success
    ) = flow_anular_log_loaded_ok()
    try:
        after = take_fullscreen_screenshot(BASE_DIR, "after_anular_log_loaded_ok", window)
        return create_report(
            TestName="Anular Carga Log OK",
            Url="Desktop/FlexoScanner/CargarLogs",
            HttpMethod="UIAutomation",
            Input={},
            StatusCode=200,
            Output={},
            AllAssertionsPassed=success,
            Description=(
                "Debe permitir anular la carga de un log ya insertado en el sistema"
            ),
            BeforeImagePath=before,
            AfterImagePath=after
        )
    finally:
        close_application(window)