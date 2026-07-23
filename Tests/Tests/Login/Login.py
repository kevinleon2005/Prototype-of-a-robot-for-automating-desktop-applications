from pywinauto import Application
from pywinauto import Desktop

# ===========================================================
# CONFIGURACIÓN
# ===========================================================

FLEXO_SCANNER_EXE = (
    r"C:\Fuentes\ParadoMaquina\FlexoScannerIndustrial.exe"
)

OK_ROLE = "Administrador"
OK_USER = "admin"
OK_PASS = "admin"

OK_TWO_ROLE = "Operario"
OK_TWO_USER = "operario"
OK_TWO_PASS = "operario"

BAD_ROLE = "Administrador"
BAD_USER = "admin"
BAD_PASS = "admin2"

BAD_TWO_ROLE = "Operario"
BAD_TWO_USER = "operario"
BAD_TWO_PASS = "operario2"

# ===========================================================
# HELPERS
# ===========================================================

def open_application():

    app = Application(
        backend="uia"
    ).start(FLEXO_SCANNER_EXE)

    login_window = Desktop(
        backend="uia"
    ).window(
        title="Login"
    )

    login_window.wait(
        "visible",
        timeout=20
    )

    return app, login_window

def _select_role(login_window, role):

    combo = login_window.child_window(
        auto_id="cbRol",
        control_type="ComboBox"
    )

    combo.select(role)

def _fill_username(login_window, username):

    field = login_window.child_window(
        auto_id="txtUsuario",
        control_type="Edit"
    )

    field.set_edit_text("")
    field.type_keys(
        username,
        with_spaces=True
    )

def _fill_password(login_window, password):

    field = login_window.child_window(
        auto_id="txtPassword",
        control_type="Edit"
    )

    field.set_edit_text("")
    field.type_keys(
        password,
        with_spaces=True
    )

def _click_login(login_window):

    login_window.child_window(
        auto_id="btnIngresar",
        control_type="Button"
    ).click_input()

def _main_window_visible(timeout_sec=20):

    try:

        window = Desktop(
            backend="uia"
        ).window(
            title="Flexo Scanner"
        )

        window.wait(
            "visible",
            timeout=timeout_sec
        )

        return window

    except Exception:
        return None


# ===========================================================
# LOGIN OK & FAIL
# ===========================================================

def login_ok(
        username,
        password,
        role=OK_ROLE):

    app, login_window = open_application()

    _select_role(
        login_window,
        role
    )

    _fill_username(
        login_window,
        username
    )

    _fill_password(
        login_window,
        password
    )

    _click_login(
        login_window
    )

    main_window = _main_window_visible()

    if not main_window:
        raise RuntimeError(
            "No apareció la ventana principal de Flexo Scanner."
        )

    return main_window

def login_fail(
        username,
        password,
        role=BAD_ROLE):

    app, login_window = open_application()

    _select_role(
        login_window,
        role
    )

    _fill_username(
        login_window,
        username
    )

    _fill_password(
        login_window,
        password
    )

    _click_login(
        login_window
    )

    return login_window

def login_operator_ok(
        username,
        password,
        role=OK_ROLE):

    app, login_window = open_application()

    _select_role(
        login_window,
        role
    )

    _fill_username(
        login_window,
        username
    )

    _fill_password(
        login_window,
        password
    )

    _click_login(
        login_window
    )

    main_window = _main_window_visible()

    if not main_window:
        raise RuntimeError(
            "No apareció la ventana principal de Flexo Scanner."
        )

    return main_window

def login_operator_fail(
        username,
        password,
        role=BAD_ROLE):

    app, login_window = open_application()

    _select_role(
        login_window,
        role
    )

    _fill_username(
        login_window,
        username
    )

    _fill_password(
        login_window,
        password
    )

    _click_login(
        login_window
    )

    return login_window

__all__ = [
    "login_ok",
    "login_fail",
    "login_operator_ok",
    "login_operator_fail",
    "open_application",
    "OK_ROLE",
    "OK_USER",
    "OK_PASS",
    "BAD_ROLE",
    "BAD_USER",
    "BAD_PASS"
    "OK_TWO_ROLE",
    "OK_TWO_USER",
    "OK_TWO_PASS",
    "BAD_TWO_ROLE",
    "BAD_TWO_USER",
    "BAD_TWO_PASS"
]