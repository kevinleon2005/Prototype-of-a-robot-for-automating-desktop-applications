import os as _os
import time

from pywinauto import Desktop
from pywinauto.keyboard import send_keys
from Tests.Core.Screenshot import take_fullscreen_screenshot as _screenshot
from Flows.LoginFlow import flow_login_operator_ok

_BASE_DIR = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))

def _click_button_accept(window):
    button = window.child_window(
        title="Aceptar",
        auto_id="btnAceptar",
        control_type="Button"
    )
    button.click_input()

def _click_button_start(window):
    button = window.child_window(
        title="Iniciar",
        auto_id="btnIniciar",
        control_type="Button"
    )
    button.click_input()
   
def _click_button_stop(window):
    button = window.child_window(
        title="Detener",
        auto_id="btnDetener",
        control_type="Button"
    )
    button.click_input()

def _click_confirm_scan(j):
    send_keys("{ENTER}")

def _select_raffle(window,
                   raffle_to_scan):
    combo = window.child_window(
        auto_id="cbLotes",
        control_type="ComboBox"
    )
    combo.select(
        raffle_to_scan
    )

def _validate_scan(window):

    return window.child_window(
        auto_id="cbLotes",
        control_type="ComboBox"
    ).exists()

def flow_scan_duplicate_codes_ok(raffle_to_scan="LOTERIA DE CUNDINAMARCA - 4911"):
    
    # Iniciar Sesión
    main_window, user, pwd, _ = (
        flow_login_operator_ok()
    )
    
    # Seleccionar el sorteo
    _select_raffle(
        main_window,
        raffle_to_scan
    )
    
    # Darle al botón 'Iniciar
    _click_button_start(
        main_window
    )
    time.sleep(2)

    # Confirmar el escaneo
    _click_confirm_scan(
        main_window,
    )
    time.sleep(2)
    
    # Tomar captura de pantalla de antes del testeo
    before = _screenshot(
        _BASE_DIR,
        "before_scan_duplicate_codes_ok",
        main_window
    )
    
    # Darle al botón de 'Aceptar'
    _click_button_accept(
        main_window
    )
    time.sleep(4)
    
    # Enviar el resultado
    success = _validate_scan(
        main_window
    )

    return (
        main_window,
        before,
        success
    )
    
def flow_stop_scan_duplicate_codes_ok(raffle_to_scan="LOTERIA DE CUNDINAMARCA - 4811"):
    # Iniciar Sesión
    main_window, user, pwd, _ = (
        flow_login_operator_ok()
    )
    
    # Seleccionar el sorteo
    _select_raffle(
        main_window,
        raffle_to_scan
    )
    
    # Darle al botón 'Iniciar'
    _click_button_start(
        main_window
    )
    time.sleep(2)

    # Confirmar el escaneo
    _click_confirm_scan(
        main_window,
    )
    time.sleep(2)
    
    # Darle al botón de 'Aceptar'
    _click_button_accept(
        main_window
    )
    time.sleep(5)
    
    # Tomar captura de pantalla de antes del testeo
    before = _screenshot(
        _BASE_DIR,
        "before_stop_scan_duplicate_codes_ok",
        main_window
    )
    
    # Darle al botón 'Detener'
    _click_button_stop(
        main_window
    )
    time.sleep(2)
    
    # Enviar el resultado
    success = _validate_scan(
        main_window
    )

    return (
        main_window,
        before,
        success
    )