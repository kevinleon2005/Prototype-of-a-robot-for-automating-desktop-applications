import os, traceback, shutil, ast, time
from datetime import datetime
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
from io import BytesIO

from Tests.Core.Screenshot import (take_fullscreen_screenshot)

_TEMPLATE_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "Templates",
    "TEC-MAN-023 MANUAL DEL USUARIO LOGICH.docx",
)
_REPORTS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "Reports",
)
_FLOWS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "Flows",
)
_FLOW_SELECTOR_SOURCES = [
    ("6.7", "Detalle operativo del módulo Carga de archivos", os.path.join(_FLOWS_DIR, "LogsFlow.py"), "logs"),
    ("6.8", "Detalle operativo de los módulos de escanéo", os.path.join(_FLOWS_DIR, "ScansFlow.py"), "scans"),
    ("6.9", "Detalle operativo del módulo Reportes", os.path.join(_FLOWS_DIR, "StoppageReportFlow.py"), "stoppagereport"),
]

_SELECTOR_TITLE_OVERRIDES = {

    #
    # LOGIN
    #

    "login_window":
        "Ventana de Inicio de Sesión",

    "role_selector":
        "Selector de Rol",

    "user_input":
        "Campo Usuario",

    "password_input":
        "Campo Contraseña",

    "login_button":
        "Botón Ingresar",

    #
    # CARGAR LOGS
    #

    "logs_button":
        "Botón Logs",

    "load_logs_window":
        "Ventana Cargar Logs",

    "lottery_input":
        "Campo Número de Sorteo",

    "client_selector":
        "Selector Cliente",

    "printer_selector":
        "Selector Impresora",

    "load_log_button":
        "Botón Cargar Log",

    "csv_file_selector":
        "Selector Archivo CSV",

    #
    # ESCANEO
    #

    "raffle_selector":
        "Selector de Sorteo",

    "start_scan_button":
        "Botón Iniciar",

    "accept_scan_button":
        "Botón Aceptar",

    "stop_scan_button":
        "Botón Detener",

    #
    # REPORTES
    #

    "machine_stoppage_report_button":
        "Botón Reporte Paradas",

    "save_report_window":
        "Ventana Guardar Reporte",

    "save_report_button":
        "Botón Guardar",

    #
    # EVIDENCIAS DEL MANUAL
    #

    "before_login":
        "Inicio de Sesión",

    "before_load_log":
        "Carga de Logs",

    "before_scan":
        "Escaneo de Códigos Duplicados",

    "before_stop_scan":
        "Detener Escaneo",

    "before_stoppage_report":
        "Reporte de Paradas de Máquina"
}

# Definición de contenido- Todo el texto específico del Sistema Flexo Scanner
_OBJETIVO = (
    "Describir el uso de la aplicación Flexo Scanner "
    "para la carga de archivos CSV, escaneo de códigos "
    "duplicados y generación de reportes de paradas."
)

_ALCANCE = (  
    "Aplica a los usuarios Administrador y Operador "
    "autorizados para utilizar Flexo Scanner."
)

_DEFINICIONES = [
    "Sorteo: lote asociado a una lotería.",
    "Log: archivo CSV utilizado para cargar información.",
    "Código Duplicado: código detectado múltiples veces.",
    "Parada de Máquina: evento registrado durante el proceso de producción.",
    "Cliente: entidad propietaria del sorteo.",
    "Impresora: dispositivo Flexo asociado al proceso.",
    "CSV: archivo de texto separado por comas.",
    "Reporte: archivo generado por la aplicación."
]

_POLITICAS = "No aplica."

_CONDICIONES = [
    "Contar con acceso a la red interna donde está publicado el sistema.",
    "Acceder al sistema desde la URL: http://192.168.44.2:8011/",
    "Utilizar un navegador actualizado (Chrome 110+ o Edge 110+).",
    "Disponer de credenciales de usuario (correo y contraseña) "
    "suministradas por el administrador del sistema.",
    "El equipo de cómputo del operador debe tener conexión estable a la red "
    "interna durante toda la sesión de trabajo.",
]

_PROCEDIMIENTO = [
    {
        "number": "6.1",
        "title": "Inicio de Sesión",
        "intro": "Permite acceder a Flexo Scanner utilizando las credenciales asignadas.",
        "image": "before_login",
        "steps": [
            "Abrir Flexo Scanner.",
            "Seleccionar el rol.",
            "Ingresar usuario.",
            "Ingresar contraseña.",
            "Presionar Ingresar."
        ]
    },

    {
        "number": "6.2",
        "title": "Carga de Logs",
        "intro": "Permite cargar archivos CSV asociados a un sorteo.",
        "image": "before_load_log",
        "steps": [
            "Presionar el botón Logs.",
            "Ingresar el número del sorteo.",
            "Seleccionar el cliente.",
            "Seleccionar la impresora.",
            "Presionar Cargar Log.",
            "Seleccionar el archivo CSV.",
            "Presionar Abrir."
        ]
    },

    {
        "number": "6.3",
        "title": "Escaneo de Códigos Duplicados",
        "intro": "Permite ejecutar el proceso de escaneo de códigos duplicados.",
        "image": "before_scan",
        "steps": [
            "Seleccionar el sorteo.",
            "Presionar Iniciar.",
            "Confirmar el escaneo.",
            "Aceptar el mensaje de confirmación."
        ]
    },

    {
        "number": "6.4",
        "title": "Detener Escaneo",
        "intro": "Permite detener un proceso de escaneo que se encuentra en ejecución.",
        "image": "before_stop_scan",
        "steps": [
            "Seleccionar un sorteo.",
            "Iniciar el proceso.",
            "Presionar Detener."
        ]
    },

    {
        "number": "6.5",
        "title": "Reporte de Paradas",
        "intro": "Permite generar y guardar reportes de paradas de máquina.",
        "image": "before_stoppage_report",
        "steps": [
            "Seleccionar el sorteo.",
            "Presionar Reporte Paradas.",
            "Seleccionar la ubicación de almacenamiento.",
            "Presionar Guardar."
        ]
    }
]

# Capturas de pantalla de forma manual

def _capture_manual_screenshots() -> dict:

    import time as _t

    shots = {}

    def _shot(window, *keys):

        try:

            image_path = take_fullscreen_screenshot(
                _REPORTS_DIR,
                "manual",
                window
            )

            for key in keys:
                shots[key] = image_path

        except Exception:
            traceback.print_exc()

    main_window = None

    try:

        from Tests.Tests.Login.Login import (
            OK_USER,
            OK_PASS,
            open_application,
            _select_role,
            _fill_username,
            _fill_password,
            _click_login,
            _main_window_visible
        )

        #
        # ── LOGIN ─────────────────────────────────────────────
        #

        app, login_window = open_application()

        _t.sleep(1)

        _shot(
            login_window,
            "before_login"
        )

        _select_role(
            login_window,
            "Administrador"
        )

        _fill_username(
            login_window,
            OK_USER
        )

        _fill_password(
            login_window,
            OK_PASS
        )

        _click_login(
            login_window
        )

        main_window = (
            _main_window_visible()
        )

        if not main_window:
            return shots

        _t.sleep(1)

        #
        # ── CARGA DE LOGS ────────────────────────────────────
        #

        try:

            logs_button = main_window.child_window(
                auto_id="btnCargar",
                control_type="Button"
            )

            logs_button.click_input()

            _t.sleep(1)

            load_logs_window = main_window.child_window(
                title="Cargar Logs",
                auto_id="FormLog",
                control_type="Window"
            )

            _shot(
                load_logs_window,
                "before_load_log",
                "load_logs_window",
                "lottery_input",
                "client_selector",
                "printer_selector",
                "load_log_button"
            )

        except Exception:
            traceback.print_exc()

        #
        # ── ESCANEO ──────────────────────────────────────────
        #

        try:

            main_window.set_focus()

            _shot(
                main_window,
                "before_scan",
                "raffle_selector",
                "start_scan_button"
            )

        except Exception:
            traceback.print_exc()

        #
        # ── DETENER ESCANEO ──────────────────────────────────
        #

        try:

            _shot(
                main_window,
                "before_stop_scan",
                "stop_scan_button"
            )

        except Exception:
            traceback.print_exc()

        #
        # ── REPORTE DE PARADAS ───────────────────────────────
        #

        try:

            _shot(
                main_window,
                "before_stoppage_report",
                "machine_stoppage_report_button",
                "save_report_window",
                "save_report_button"
            )

        except Exception:
            traceback.print_exc()

    except Exception:

        traceback.print_exc()

    finally:

        try:

            if main_window:

                from Tests.Core.Application import (
                    close_application
                )

                close_application(
                    main_window
                )

        except Exception:
            pass

    return shots

# Helpers

def _clear_paragraph(paragraph):
    for run in paragraph.runs:
        run.text = ""
    p_elem = paragraph._p
    for r in p_elem.findall(qn("w:r")):
        p_elem.remove(r)
    for r in p_elem.findall(qn("w:hyperlink")):
        p_elem.remove(r)

def _set_paragraph_text(paragraph, text):
    _clear_paragraph(paragraph)
    return paragraph.add_run(text)

def _move_paragraph_before(paragraph, anchor_paragraph):
    if anchor_paragraph is None:
        return paragraph
    anchor_paragraph._p.addprevious(paragraph._p)
    return paragraph

def _insert_paragraph_before(doc, anchor_paragraph, text="", style_name="Normal"):
    p = doc.add_paragraph(style=style_name)
    if text:
        p.add_run(text)
    return _move_paragraph_before(p, anchor_paragraph)

def _insert_picture_before(
    doc,
    anchor_paragraph,
    image_path,
    width
):

    doc.add_picture(
        image_path,
        width=width
    )

    return _move_paragraph_before(
        doc.paragraphs[-1],
        anchor_paragraph
    )

def _load_selector_keys_from_file(file_path):
    try:
        source = open(file_path, "r", encoding="utf-8-sig").read()
        module = ast.parse(source)
        for node in module.body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id == "X":
                        return list(ast.literal_eval(node.value).keys())
    except Exception:
        return []
    return []

def _selector_screenshot_keys(selector_key, flow_group):
    if selector_key in {
        "login_window",
        "role_selector",
        "user_input",
        "password_input",
        "login_button",
    }:
        return ["before_login"]
    if selector_key == "logs_button":
        return ["load_logs_window"]
    if selector_key == "load_logs_window":
        return ["load_logs_window"]
    if selector_key == "lottery_input":
        return ["load_logs_window"]
    if selector_key == "client_selector":
        return ["load_logs_window"]
    if selector_key == "printer_selector":
        return ["load_logs_window"]
    if selector_key == "load_log_button":
        return ["load_logs_window"]
    if selector_key in {
        "csv_file_selector",
        "open_file_button",
        "file_dialog",
    }:
        return ["load_logs_window"]
    if selector_key == "raffle_selector":
        return ["before_scan"]
    if selector_key == "start_scan_button":
        return ["before_scan"]
    if selector_key == "accept_scan_button":
        return ["before_scan"]
    if selector_key == "confirm_scan":
        return ["before_scan"]
    if selector_key == "stop_scan_button":
        return ["before_stop_scan"]
    if selector_key == "machine_stoppage_report_button":
        return ["before_stoppage_report"]
    if selector_key == "save_report_window":
        return ["before_stoppage_report"]
    if selector_key == "save_report_button":
        return ["before_stoppage_report"]
    if selector_key == "before_login":
        return ["before_login"]
    if selector_key == "before_load_log":
        return ["before_load_log"]
    if selector_key == "before_scan":
        return ["before_scan"]
    if selector_key == "before_stop_scan":
        return ["before_stop_scan"]
    if selector_key == "before_stoppage_report":
        return ["before_stoppage_report"]
    if flow_group == "login":
        return ["before_login"]
    if flow_group == "logs":
        return ["before_load_log"]
    if flow_group == "scan":
        return ["before_scan"]
    if flow_group == "report":
        return ["before_stoppage_report"]
    return ["before_login"]

def _selector_steps(selector_key, title, flow_group):

    view_text = {
        "login": "la ventana de inicio de sesión",
        "logs": "la vista de Cargar Logs",
        "scan": "la vista de Escaneo de Códigos Duplicados",
        "report": "la vista de Reporte de Paradas de Máquina",
    }.get(
        flow_group,
        "la vista correspondiente de Flexo Scanner"
    )

    return [
        f"Ubique el control \"{title}\" dentro de {view_text}.",
        "Verifique que el elemento se encuentre visible y disponible antes de continuar con la operación.",
    ]

def _build_selector_detail_sections():
    sections = []
    for section_number, section_title, file_path, flow_group in _FLOW_SELECTOR_SOURCES:
        selector_keys = _load_selector_keys_from_file(file_path)
        if not selector_keys:
            continue

        subsections = []
        for index, selector_key in enumerate(selector_keys, start=1):
            title = _SELECTOR_TITLE_OVERRIDES.get(selector_key, selector_key.replace("_", " ").strip())
            subsections.append({
                "number": f"{section_number}.{index}",
                "title": title,
                "paragraphs": [
                    f"Esta subsección describe de forma puntual el control \"{title}\" dentro de la operación normal del sistema.",
                    "Use esta referencia para identificar el elemento en pantalla y comprender su función dentro del proceso operativo.",
                ],
                "steps": _selector_steps(selector_key, title, flow_group),
                "screenshot_keys": _selector_screenshot_keys(selector_key, flow_group),
            })

        sections.append({
            "number": section_number,
            "title": section_title,
            "intro": (
                "Las subsecciones siguientes descomponen el flujo hasta el nivel de controles, "
                "campos, botones, rutas y validaciones visibles durante la operación del sistema."
            ),
            "subsections": subsections,
        })

    return sections

# Main generator
def generate_user_manual(output_dir: str = None) -> str:
    if output_dir is None:
        output_dir = _REPORTS_DIR
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_path = os.path.join(output_dir, f"Manual_Usuario_Flexo_Scanner_{timestamp}.docx")

    procedure_sections = _PROCEDIMIENTO + _build_selector_detail_sections()

    # Capture screenshots of the live app before modifying the document
    screenshots = _capture_manual_screenshots()

    # Copy template to preserve header / footer / styles
    shutil.copy(_TEMPLATE_PATH, out_path)
    doc = Document(out_path)

    paragraphs = doc.paragraphs

    def _find(text_fragment, start=0):
        for i, p in enumerate(paragraphs[start:], start):
            if text_fragment.lower() in p.text.lower():
                return i
        return -1

    # ---- OBJETIVO --------------------------------------------------------
    idx = _find("OBJETIVO:")
    if idx >= 0 and idx + 1 < len(paragraphs):
        _set_paragraph_text(paragraphs[idx + 1], _OBJETIVO)
        i = idx + 2
        while i < len(paragraphs) and "ALCANCE" not in paragraphs[i].text.upper():
            _clear_paragraph(paragraphs[i])
            i += 1

    # ---- ALCANCE ---------------------------------------------------------
    idx = _find("ALCANCE:")
    if idx >= 0 and idx + 1 < len(paragraphs):
        _set_paragraph_text(paragraphs[idx + 1], _ALCANCE)
        i = idx + 2
        while i < len(paragraphs) and "DEFINICIONES" not in paragraphs[i].text.upper():
            _clear_paragraph(paragraphs[i])
            i += 1

    # ---- DEFINICIONES ----------------------------------------------------
    idx = _find("DEFINICIONES:")
    if idx >= 0:
        def_start = idx + 1
        i = def_start
        while i < len(paragraphs) and "POLITICAS" not in paragraphs[i].text.upper():
            _clear_paragraph(paragraphs[i])
            i += 1
        def_end = i
        available = def_end - def_start
        for j, definition in enumerate(_DEFINICIONES):
            if j < available:
                p = paragraphs[def_start + j]
                p.style = doc.styles["List Paragraph"]
                p.add_run(definition)

    # ---- POLITICAS -------------------------------------------------------
    idx = _find("POLITICAS:")
    if idx >= 0 and idx + 1 < len(paragraphs):
        _set_paragraph_text(paragraphs[idx + 1], _POLITICAS)
        i = idx + 2
        while i < len(paragraphs) and "CONDICIONES" not in paragraphs[i].text.upper():
            _clear_paragraph(paragraphs[i])
            i += 1

    # ---- CONDICIONES GENERALES ------------------------------------------
    idx = _find("CONDICIONES GENERALES:")
    if idx >= 0:
        cond_start = idx + 1
        i = cond_start
        while i < len(paragraphs) and "PROCEDIMIENTO" not in paragraphs[i].text.upper():
            _clear_paragraph(paragraphs[i])
            i += 1
        cond_end = i
        available = cond_end - cond_start
        for j, cond in enumerate(_CONDICIONES):
            if j < available:
                p = paragraphs[cond_start + j]
                p.style = doc.styles["List Paragraph"]
                p.add_run(cond)

    # ---- PROCEDIMIENTO ---------------------------------------------------
    idx = _find("PROCEDIMIENTO:")
    if idx >= 0:
        idx_anexos = _find("ANEXOS", start=idx + 1)
        clear_end = idx_anexos if idx_anexos >= 0 else len(paragraphs)

        for i in range(idx + 1, clear_end):
            _clear_paragraph(paragraphs[i])

        anchor_paragraph = paragraphs[idx_anexos] if idx_anexos >= 0 else None

        # Screenshot caption labels
        _CAPTIONS = {
            # LOGIN
            "before_login":"Figura: Pantalla de inicio de sesión de Flexo Scanner.",
            "login_window": "Figura: Ventana de inicio de sesión.",
            "main_window": "Figura: Vista principal de Flexo Scanner después de autenticarse.",

            # CARGAR LOGS
            "load_logs_window": "Figura: Ventana de Cargar Logs.",
            "logs_button": "Figura: Acceso a la funcionalidad de Carga de Logs.",
            "lottery_input": "Figura: Campo para ingresar el número del sorteo.",
            "client_selector": "Figura: Selector de cliente asociado al sorteo.",
            "printer_selector": "Figura: Selector de impresora.",
            "load_log_button": "Figura: Botón utilizado para cargar el archivo de logs.",
            "csv_file_selector": "Figura: Selección del archivo CSV que será cargado en el sistema.",
            "open_file_button": "Figura: Confirmación de apertura del archivo CSV.",
            "before_load_log": "Figura: Vista completa de la carga de logs antes de ejecutar la operación.",

            # ESCANEO
            "raffle_selector": "Figura: Selector de sorteo para realizar el escaneo.",
            "start_scan_button": "Figura: Botón para iniciar el proceso de escaneo.",
            "accept_scan_button": "Figura: Confirmación del inicio del escaneo.",
            "confirm_scan": "Figura: Mensaje de confirmación del proceso de escaneo.",
            "stop_scan_button": "Figura: Botón para detener el escaneo en ejecución.",
            "before_scan": "Figura: Vista de escaneo de códigos duplicados antes de iniciar el proceso.",
            "before_stop_scan": "Figura: Escaneo en ejecución antes de detener el proceso.",
            
            # REPORTE DE PARADAS
            "machine_stoppage_report_button": "Figura: Acceso a la generación del reporte de paradas de máquina.",
            "save_report_window": "Figura: Ventana Guardar como para almacenar el reporte generado.",
            "save_report_button": "Figura: Botón Guardar del reporte de paradas.",
            "before_stoppage_report": "Figura: Vista previa de la generación del reporte de paradas de máquina.",

            # EVIDENCIAS GENERALES
            "post_login": "Figura: Vista principal de Flexo Scanner.",
            "menu_navigation": "Figura: Controles principales disponibles para el usuario.",
            "stoppage_report": "Figura: Generación del reporte de paradas de máquina.",
            "scan_duplicates": "Figura: Escaneo de códigos duplicados.",
            "stop_scan": "Figura: Proceso de detención del escaneo.",
            "file_dialog": "Figura: Ventana de selección de archivo.",
            "save_dialog": "Figura: Ventana de guardado de reportes."
        }

        for section in procedure_sections:
            header_p = _insert_paragraph_before(
                doc,
                anchor_paragraph,
                style_name="Normal"
            )

            run = header_p.add_run(
                f"{section['number']}  {section['title']}"
            )

            run.bold = True
            run.font.size = Pt(11)

            #
            # Secciones simples de Flexo Scanner
            #
            if "subsections" not in section:

                for step in section.get("steps", []):

                    _insert_paragraph_before(
                        doc,
                        anchor_paragraph,
                        step,
                        style_name="List Paragraph"
                    )

                image_key = section.get("image")

                if image_key in screenshots:

                    try:

                        _insert_picture_before(
                            doc,
                            anchor_paragraph,
                            screenshots[image_key],
                            width=Inches(5.5)
                        )

                        caption_p = _insert_paragraph_before(
                            doc,
                            anchor_paragraph,
                            style_name="Normal"
                        )

                        cap_run = caption_p.add_run(
                            _CAPTIONS.get(
                                image_key,
                                ""
                            )
                        )

                        cap_run.italic = True
                        cap_run.font.size = Pt(9)
                        cap_run.font.color.rgb = RGBColor(
                            0x60,
                            0x60,
                            0x60
                        )

                    except Exception:
                        pass

                _insert_paragraph_before(
                    doc,
                    anchor_paragraph,
                    style_name="Normal"
                )

                continue

            #
            # Secciones detalladas por selectores
            #
            _insert_paragraph_before(
                doc,
                anchor_paragraph,
                section.get("intro", ""),
                style_name="Normal"
            )

            for subsection in section["subsections"]:
                sub_p = _insert_paragraph_before(doc, anchor_paragraph, style_name="Normal")
                sub_run = sub_p.add_run(f"{subsection['number']}  {subsection['title']}")
                sub_run.bold = True
                sub_run.font.size = Pt(10)

                for paragraph_text in subsection.get("paragraphs", []):
                    _insert_paragraph_before(doc, anchor_paragraph, paragraph_text, style_name="Normal")

                for step in subsection.get("steps", []):
                    _insert_paragraph_before(doc, anchor_paragraph, step, style_name="List Paragraph")

                for key in subsection.get("screenshot_keys", []):
                    if key in screenshots:
                        try:
                            _insert_picture_before(doc, anchor_paragraph, screenshots[key], width=Inches(5.5))
                            caption_p = _insert_paragraph_before(doc, anchor_paragraph, style_name="Normal")
                            cap_run = caption_p.add_run(_CAPTIONS.get(key, ""))
                            cap_run.italic = True
                            cap_run.font.size = Pt(9)
                            cap_run.font.color.rgb = RGBColor(0x60, 0x60, 0x60)
                            caption_p.paragraph_format.space_after = Pt(6)
                        except Exception:
                            pass

                _insert_paragraph_before(doc, anchor_paragraph, style_name="Normal")

            _insert_paragraph_before(doc, anchor_paragraph, style_name="Normal")

        doc.save(out_path)
        print(f"[UserManual] Generated: {out_path}")
        return out_path

if __name__ == "__main__":
    path = generate_user_manual()
    print(f"Manual saved to: {path}")