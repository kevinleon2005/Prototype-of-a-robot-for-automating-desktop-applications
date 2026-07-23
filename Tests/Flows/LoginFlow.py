import os as _os
import time as _time

from Tests.Core.Screenshot import (
    take_fullscreen_screenshot as _screenshot
)

from Tests.Tests.Login import (OK_ROLE,
                               OK_USER,
                               OK_PASS,
                               BAD_ROLE,
                               BAD_USER,
                               BAD_PASS,
                               OK_TWO_ROLE,
                               OK_TWO_USER,
                               OK_TWO_PASS,
                               BAD_TWO_ROLE,
                               BAD_TWO_USER,
                               BAD_TWO_PASS)

from Tests.Tests.Login.Login import (open_application,
                                     _select_role,
                                     _fill_username,
                                     _fill_password,
                                     _click_login,
                                     _main_window_visible)

_BASE_DIR = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))

def _capture_before(
        prefix,
        window):

    _time.sleep(0.5)

    return _screenshot(
        _BASE_DIR,
        prefix,
        window
    )

def flow_login_ok():

    app, login_window = open_application()

    _select_role(
        login_window,
        OK_ROLE
    )

    _fill_username(
        login_window,
        OK_USER
    )

    _fill_password(
        login_window,
        OK_PASS
    )

    before = _capture_before(
        "before_login_ok",
        login_window
    )

    _click_login(
        login_window
    )

    window = _main_window_visible()

    if not window:
        raise RuntimeError(
            "No apareció la ventana principal de Flexo Scanner."
        )

    return (
        window,
        OK_USER,
        OK_PASS,
        before
    )

def flow_login_error():

    app, login_window = open_application()

    _select_role(
        login_window,
        BAD_ROLE
    )

    _fill_username(
        login_window,
        BAD_USER
    )

    _fill_password(
        login_window,
        BAD_PASS
    )

    before = _capture_before(
        "before_login_error",
        login_window
    )

    _click_login(
        login_window
    )

    _time.sleep(2)

    return (
        login_window,
        BAD_USER,
        BAD_PASS,
        before
    )

def flow_login_operator_ok():

    app, login_window = open_application()

    _select_role(
        login_window,
        OK_TWO_ROLE
    )

    _fill_username(
        login_window,
        OK_TWO_USER
    )

    _fill_password(
        login_window,
        OK_TWO_PASS
    )

    before = _capture_before(
        "before_login_operator_ok",
        login_window
    )

    _click_login(
        login_window
    )

    window = _main_window_visible()

    if not window:
        raise RuntimeError(
            "No apareció la ventana principal de Flexo Scanner."
        )

    return (
        window,
        OK_TWO_USER,
        OK_TWO_PASS,
        before
    )

def flow_login_operator_error():

    app, login_window = open_application()

    _select_role(
        login_window,
        BAD_TWO_ROLE
    )

    _fill_username(
        login_window,
        BAD_TWO_USER
    )

    _fill_password(
        login_window,
        BAD_TWO_PASS
    )

    before = _capture_before(
        "before_login_operator_error",
        login_window
    )

    _click_login(
        login_window
    )

    _time.sleep(2)

    return (
        login_window,
        BAD_TWO_USER,
        BAD_TWO_PASS,
        before
    )