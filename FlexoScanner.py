import os, sys, argparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TESTS_DIR = os.path.join(BASE_DIR, "Tests")
if TESTS_DIR not in sys.path:
    sys.path.insert(0, TESTS_DIR)

def main():
    parser = argparse.ArgumentParser(description="Sistema Flexo Scanner - Selector de interfaz")
    parser.add_argument("--gui", action="store_true", help="Lanzar GUI (Tkinter)")
    parser.add_argument("--web", action="store_true", help="Lanzar web (Flask)")
    args = parser.parse_args()

    if args.web:
        from Tests.UI_Menu.WebLauncher import app
        app.run(port=5000, debug=True)
        return

    # Por defecto o --gui
    from Tests.UI_Menu.GuiMenu import run_gui
    run_gui()

if __name__ == "__main__":
    main()


# Impresiones que hace el programa al ejecutarse para saber los selectores de la app de escritorio:

# from pywinauto import Desktop

# windows = Desktop(backend="uia").windows()

# for w in windows:
#     print(f"TÍTULO: {w.window_text()}")

# from pywinauto import Desktop

# window = Desktop(backend="uia").window(title="Cargar Logs")

# window.print_control_identifiers()


# from pywinauto import Desktop

# window = Desktop(
#     backend="uia"
# ).window(
#     title="Flexo Scanner"
# )

# window.print_control_identifiers()