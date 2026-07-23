import os as _os
import time

from pywinauto import Desktop
from pywinauto.keyboard import send_keys
from Tests.Core.Screenshot import take_fullscreen_screenshot as _screenshot
from Flows.LoginFlow import flow_login_ok

_BASE_DIR = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))

def _click_button_annular(load_logs_window):

    button = load_logs_window.child_window(
        title="Anular Fila 1",
        control_type="Button"
    )

    button.wait(
        "visible",
        timeout=10
    )

    button.click_input()

def _click_button_load_log(load_logs_window):
    button = load_logs_window.child_window(
        title="Cargar Log",
        auto_id="btnCargar",
        control_type="Button"
    )
    button.set_focus()
    button.click_input()

def _click_button_logs(window):
    button = window.child_window(
        auto_id="btnCargar",
        control_type="Button"
    )
    button.click_input()

def _click_confirm_annulation(j):
    send_keys("{ENTER}")

def _fill_raffle(
        load_logs_window,
        raffle):
    field = load_logs_window.child_window(
        auto_id="txtLottery",
        control_type="Edit"
    )
    field.set_edit_text(
        str(raffle)
    )

def _get_load_logs_window():
    main_window = Desktop(
        backend="uia"
    ).window(
        title="Flexo Scanner"
    )
    load_logs = main_window.child_window(
        title="Cargar Logs",
        auto_id="FormLog",
        control_type="Window"
    )
    load_logs.wait(
        "visible",
        timeout=10
    )
    return load_logs

def _select_customer(load_logs_window,
                     customer):
    combo = load_logs_window.child_window(
        auto_id="cbClient",
        control_type="ComboBox"
    )
    combo.select(customer)

def _select_printer(
        load_logs_window,
        printer):

    combo = load_logs_window.child_window(
        auto_id="cbPrinter",
        control_type="ComboBox"
    )

    combo.select(printer)

def _upload_file(
        load_logs_window,
        file_path):

    open_window = load_logs_window.child_window(
        title="Abrir",
        control_type="Window"
    )

    file_name = open_window.child_window(
        auto_id="1148",
        control_type="Edit"
    )

    file_name.set_edit_text(
        file_path
    )

    open_button = open_window.child_window(
        auto_id="1",
        control_type="Button"
    )

    open_button.click_input()

def _validate_load_log(
        load_logs_window):

    lottery_field = load_logs_window.child_window(
        auto_id="txtLottery",
        control_type="Edit"
    )

    customer_combo = load_logs_window.child_window(
        auto_id="cbClient",
        control_type="ComboBox"
    )

    printer_combo = load_logs_window.child_window(
        auto_id="cbPrinter",
        control_type="ComboBox"
    )

    load_button = load_logs_window.child_window(
        auto_id="btnCargar",
        control_type="Button"
    )

    return (
        lottery_field.exists()
        and customer_combo.exists()
        and printer_combo.exists()
        and load_button.exists()
    )

def flow_load_log_ok(raffle="4911",
                     customer="LOTERIA DE CUNDINAMARCA",
                     printer="Flexo 10",
                     file=r"C:\Users\Kevin.leon\Documents\CargarLogs\CUND_4911_Output3Port.csv"):
    
    # Iniciar Sesión
    main_window, user, pwd, _ = (
        flow_login_ok()
    )

    # Darle al botón "Logs"
    _click_button_logs(
        main_window
    )
    time.sleep(1)

    # Cargar los inputs de la vista de 'Cargar Logs'
    load_logs_window = (
        _get_load_logs_window()
    )
    
    # Insertar el número del sorteo
    _fill_raffle(
        load_logs_window,
        raffle
    )

    # Seleccionar el cliente
    _select_customer(
        load_logs_window,
        customer
    )

    # Seleccionar la impresora
    _select_printer(
        load_logs_window,
        printer
    )

    # Tomar la captura de pantalla de antes del testo
    before = _screenshot(
        _BASE_DIR,
        "before_load_log_ok",
        load_logs_window
    )

    # Darle al botón de 'Cargar Log'
    _click_button_load_log(
        load_logs_window
    )

    # Cargar archivo
    _upload_file(
        load_logs_window,
        file
    )
    time.sleep(2)

    # Enviar el resultado
    success = _validate_load_log(
        load_logs_window
    )

    return (
        load_logs_window,
        before,
        success
    )

def flow_load_log_error(raffle="4811",
                        customer="LOTERIA DE CUNDINAMARCA",
                        printer="Flexo 10",
                        file=r"C:\Users\Kevin.leon\Documents\CargarLogs\CUND_4811_Output3Port.csv"):
    
    # Iniciar Sesión
    main_window, user, pwd, _ = (
        flow_login_ok()
    )

    # Darle al botón "Logs"
    _click_button_logs(
        main_window
    )
    time.sleep(1)

    # Cargar los inputs de la vista de 'Cargar Logs'
    load_logs_window = (
        _get_load_logs_window()
    )
    
    # Insertar el número del sorteo
    _fill_raffle(
        load_logs_window,
        raffle
    )

    # Seleccionar el cliente
    _select_customer(
        load_logs_window,
        customer
    )

    # Seleccionar la impresora
    _select_printer(
        load_logs_window,
        printer
    )

    # Tomar la captura de pantalla de antes del testo
    before = _screenshot(
        _BASE_DIR,
        "before_load_log_ok",
        load_logs_window
    )

    # Darle al botón de 'Cargar Log'
    _click_button_load_log(
        load_logs_window
    )

    # Cargar archivo
    _upload_file(
        load_logs_window,
        file
    )
    time.sleep(2)

    # Enviar el resultado
    success = _validate_load_log(
        load_logs_window
    )

    return (
        load_logs_window,
        before,
        success
    )
    
def flow_anular_log_loaded_ok():
    # Iniciar Sesión
    main_window, user, pwd, _ = (
        flow_login_ok()
    )

    # Darle al botón "Logs"
    _click_button_logs(
        main_window
    )
    time.sleep(1)
    
    # Cargar los inputs de la vista de 'Cargar Logs'
    load_logs_window = (
        _get_load_logs_window()
    )
    
    # Darle al botón 'Anular' que hay en raffle_to_annular
    _click_button_annular(
        load_logs_window
    )
    time.sleep(2)
    
    # Tomar la captura de pantalla de antes del testo
    before = _screenshot(
        _BASE_DIR,
        "before_anular_log_loaded_ok",
        load_logs_window
    )
    
    # Confirmar la anulación
    _click_confirm_annulation(
        main_window,
    )
    time.sleep(2)
    
    # Enviar el resultado
    success = _validate_load_log(
        load_logs_window
    )

    return (
        load_logs_window,
        before,
        success
    )