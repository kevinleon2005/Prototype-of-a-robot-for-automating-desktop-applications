import os as _os
import time

from pywinauto import Desktop
from pywinauto.keyboard import send_keys
from Tests.Core.Screenshot import take_fullscreen_screenshot as _screenshot
from Flows.LoginFlow import flow_login_operator_ok

_BASE_DIR = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))

def _click_button_machine_stoppages(window):
    button = window.child_window(
        title="Reporte Paradas",
        auto_id="btnReporte",
        control_type="Button"
    )
    button.click_input()

def _download_report(main_window):
    save_window = main_window.child_window(
        title="Guardar como",
        control_type="Window"
    )
    save_window.wait(
        "visible",
        timeout=10
    )
    save_button = save_window.child_window(
        title="Guardar",
        auto_id="1",
        control_type="Button"
    )
    save_button.click_input()

def _select_raffle(window,
                   raffle_to_scan):
    combo = window.child_window(
        auto_id="cbLotes",
        control_type="ComboBox"
    )
    combo.select(
        raffle_to_scan
    )

def _validate_stoppage_report(window):

    return window.child_window(
        auto_id="cbLotes",
        control_type="ComboBox"
    ).exists()

def flow_download_report_machine_stoppages_ok(raffle_for_download_report="LOTERIA DE CUNDINAMARCA - 4811"):
    
    # Iniciar Sesión
    main_window, user, pwd, _ = (
        flow_login_operator_ok()
    )
    
    # Seleccionar el sorteo
    _select_raffle(
        main_window,
        raffle_for_download_report
    )
    
    # Tomar captura de pantalla de antes del testeo
    before = _screenshot(
        _BASE_DIR,
        "before_download_report_machine_stoppages_ok",
        main_window
    )
    
    # Darle al botón 'Reporte Paradas'
    _click_button_machine_stoppages(
        main_window
    )
    time.sleep(2)
    
    # Descargar reporte
    _download_report(
        main_window
    )

    # Enviar el resultado
    success = _validate_stoppage_report(
        main_window
    )

    return (
        main_window,
        before,
        success
    )