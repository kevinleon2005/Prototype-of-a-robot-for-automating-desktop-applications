from dataclasses import dataclass
from typing import Iterable
import time

from selenium.webdriver.common.by import By

from Tests.Core.Screenshot import take_fullscreen_screenshot


@dataclass
class UiFeedback:
    kind: str
    text: str
    selector: str = ""


def _normalize(text: str) -> str:
    return " ".join((text or "").split()).strip().lower()


def _classify_feedback(text: str, class_name: str = "") -> str:
    normalized_text = _normalize(text)
    normalized_class = _normalize(class_name)

    success_terms = (
        "exito",
        "éxito",
        "almacenado",
        "guardado",
        "creado",
        "actualizado",
        "eliminado",
        "registrado",
        "agregado",
        "añadido",
        "aplicado",
        "correctamente",
        "realizado",
    )
    error_terms = (
        "error",
        "fallo",
        "falló",
        "no se pudo",
        "no pudo",
        "no fue posible",
        "inválid",
        "duplic",
        "requerid",
        "selecciona",
        "seleccione",
        "falt",
        "incorrect",
        "rechaz",
        "deneg",
        "advertenc",
        "warning",
    )

    if any(term in normalized_class for term in ("success", "toast-success", "alert-success", "swal2-success")):
        return "success"
    if any(term in normalized_class for term in ("error", "danger", "toast-error", "alert-danger", "swal2-error")):
        return "error"

    if any(term in normalized_text for term in success_terms):
        return "success"
    if any(term in normalized_text for term in error_terms):
        return "error"

    return "unknown"


def _iter_visible_elements(driver, selectors: Iterable[str]):
    for selector in selectors:
        try:
            elements = driver.find_elements(By.CSS_SELECTOR, selector)
        except Exception:
            continue
        for element in elements:
            try:
                if element.is_displayed():
                    yield selector, element
            except Exception:
                continue


def wait_for_ui_feedback(driver, timeout_sec: int = 10) -> UiFeedback:
    selectors = (
        "[role='alert']",
        "[aria-live]",
        ".toast",
        ".toast-message",
        ".toast-body",
        ".swal2-popup",
        ".swal2-container",
        ".alert",
        ".alert-success",
        ".alert-danger",
        ".notification",
        ".snackbar",
        ".message",
    )

    end_time = time.time() + timeout_sec
    while time.time() < end_time:
        for selector, element in _iter_visible_elements(driver, selectors):
            try:
                text = (element.text or element.get_attribute("textContent") or "").strip()
                if not text:
                    continue
                kind = _classify_feedback(text, element.get_attribute("class") or "")
                if kind != "unknown":
                    return UiFeedback(kind=kind, text=text, selector=selector)
            except Exception:
                continue

        try:
            candidates = driver.find_elements("css selector", "body *")
        except Exception:
            candidates = []
        for element in candidates:
            try:
                if not element.is_displayed():
                    continue
                text = (element.text or element.get_attribute("textContent") or "").strip()
                if not text:
                    continue
                kind = _classify_feedback(text, element.get_attribute("class") or "")
                if kind != "unknown":
                    return UiFeedback(kind=kind, text=text, selector="body *")
            except Exception:
                continue

        time.sleep(0.2)

    return UiFeedback(kind="unknown", text="", selector="")


def _wait_for_feedback_to_settle(driver, feedback: UiFeedback, settle_sec: float = 0.75):
    if feedback.kind == "unknown":
        return

    end_time = time.time() + settle_sec
    last_snapshot = None

    while time.time() < end_time:
        try:
            selectors = (
                feedback.selector,
                "[role='alert']",
                "[aria-live]",
                ".toast",
                ".toast-message",
                ".toast-body",
                ".swal2-popup",
                ".swal2-container",
                ".alert",
                ".alert-success",
                ".alert-danger",
                ".notification",
                ".snackbar",
                ".message",
            )
            for selector in selectors:
                if not selector:
                    continue
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                for element in elements:
                    if not element.is_displayed():
                        continue
                    text = (element.text or element.get_attribute("textContent") or "").strip()
                    if not text:
                        continue
                    kind = _classify_feedback(text, element.get_attribute("class") or "")
                    if kind == feedback.kind:
                        snapshot = (text, element.get_attribute("class") or "", element.get_attribute("style") or "")
                        if snapshot == last_snapshot:
                            return
                        last_snapshot = snapshot
                        break
        except Exception:
            pass

        time.sleep(0.15)


def capture_feedback_screenshot(base_dir: str, prefix: str, driver, timeout_sec: int = 10):
    feedback = wait_for_ui_feedback(driver, timeout_sec=timeout_sec)
    _wait_for_feedback_to_settle(driver, feedback)
    screenshot = take_fullscreen_screenshot(base_dir, prefix, driver)
    return feedback, screenshot


def build_ui_report_result(feedback: UiFeedback, expected_kind: str):
    status = 200 if feedback.kind == "success" else 400 if feedback.kind == "error" else 0
    body = {
        "kind": feedback.kind,
        "message": feedback.text,
        "selector": feedback.selector,
    }
    passed = feedback.kind == expected_kind
    return status, body, passed
