import os

from Tests.Core.Screenshot import (take_fullscreen_screenshot)
from Tests.Core.ReportBuilder import (create_report)
from Tests.Core.Application import close_application

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def login_ok_test():

    from Flows.LoginFlow import (
        flow_login_ok
    )

    window, user, pwd, before = (
        flow_login_ok()
    )

    try:

        after = take_fullscreen_screenshot(
            BASE_DIR,
            "after_login_ok",
            window
        )

        user_role = window.child_window(
            auto_id="lbUsuarioRol",
            control_type="Text"
        )

        displayed_text = (
            user_role.window_text()
        )

        success = (
            user.lower()
            in displayed_text.lower()
        )

        return create_report(
            TestName="Iniciar Sesión OK",
            Url="Desktop/FlexoScanner/Login",
            HttpMethod="UIAutomation",
            Input={
                "user": user,
                "password": "***"
            },
            StatusCode=200,
            Output={
                "logged_user": displayed_text
            },
            AllAssertionsPassed=success,
            Description="Debe permitir acceso con credenciales válidas.",
            BeforeImagePath=before,
            AfterImagePath=after
        )
    finally:
        close_application(window)

def login_error_test():

    from Flows.LoginFlow import (
        flow_login_error
    )

    window, user, pwd, before = (
        flow_login_error()
    )

    try:

        after = take_fullscreen_screenshot(
            BASE_DIR,
            "after_login_error",
            window
        )

        #
        # Si el login fue incorrecto,
        # la ventana Login debe seguir visible
        #
        success = (
            window.exists()
        )

        return create_report(
            TestName="Iniciar Sesión Error",
            Url="Desktop/FlexoScanner/Login",
            HttpMethod="UIAutomation",
            Input={
                "user": user,
                "password": "***"
            },
            StatusCode=200,
            Output={
                "result": "Acceso denegado"
            },
            AllAssertionsPassed=success,
            Description="No debe permitir acceso con credenciales inválidas.",
            BeforeImagePath=before,
            AfterImagePath=after
        )
    finally:
        close_application(window)

def login_operator_ok_test():

    from Flows.LoginFlow import (
        flow_login_operator_ok
    )

    window, user, pwd, before = (
        flow_login_operator_ok()
    )

    try:

        after = take_fullscreen_screenshot(
            BASE_DIR,
            "after_login_operator_ok",
            window
        )

        user_role = window.child_window(
            auto_id="lbUsuarioRol",
            control_type="Text"
        )

        displayed_text = (
            user_role.window_text()
        )

        success = (
            user.lower()
            in displayed_text.lower()
        )

        return create_report(
            TestName="Iniciar Sesión Operador OK",
            Url="Desktop/FlexoScanner/Login",
            HttpMethod="UIAutomation",
            Input={},
            StatusCode=200,
            Output={},
            AllAssertionsPassed=success,
            Description="Debe permitir acceso con credenciales válidas.",
            BeforeImagePath=before,
            AfterImagePath=after
        )
    finally:
        close_application(window)

def login_operator_error_test():

    from Flows.LoginFlow import (
        flow_login_operator_error
    )

    window, user, pwd, before = (
        flow_login_operator_error()
    )

    try:

        after = take_fullscreen_screenshot(
            BASE_DIR,
            "after_login_error",
            window
        )

        #
        # Si el login fue incorrecto,
        # la ventana Login debe seguir visible
        #
        success = (
            window.exists()
        )

        return create_report(
            TestName="Iniciar Sesión Operador Error",
            Url="Desktop/FlexoScanner/Login",
            HttpMethod="UIAutomation",
            Input={
                "user": user,
                "password": "***"
            },
            StatusCode=200,
            Output={
                "result": "Acceso denegado"
            },
            AllAssertionsPassed=success,
            Description="No debe permitir acceso con credenciales inválidas.",
            BeforeImagePath=before,
            AfterImagePath=after
        )
    finally:
        close_application(window)