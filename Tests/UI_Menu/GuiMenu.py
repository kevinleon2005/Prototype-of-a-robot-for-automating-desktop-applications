# GuiMenu.py
import os, sys, importlib, threading, queue, webbrowser, json, subprocess, shutil
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from Tests.Core.TestRegistry import TESTS
from Tests.Core.Screenshot import clear_screenshot_dir
from datetime import datetime

THIS_DIR = os.path.dirname(os.path.abspath(__file__))
TESTS_DIR = os.path.dirname(THIS_DIR)
if TESTS_DIR not in sys.path:
    sys.path.insert(0, TESTS_DIR)
BASE_DIR = os.path.dirname(TESTS_DIR)
PUBLISH_DIR = os.path.join(BASE_DIR, "publish")
RUNNER_EXE = os.path.join(PUBLISH_DIR, "ReportRunner.exe")
FRX_PATH = os.path.join(PUBLISH_DIR, "Templates", "TestReport.frx")
TMP_DIR = os.path.join(BASE_DIR, ".tmp")
REPORTS_DIR = os.path.join(BASE_DIR, "Tests", "Reports")
RUNTIME_LO_DIR = os.path.join(BASE_DIR, "lo_runtime", "LibreOffice_Program")
RUNTIME_SOFFICE = os.path.join(RUNTIME_LO_DIR, "program", "soffice.exe")
PROFILE_DIR = os.path.join(BASE_DIR, ".tmp", "lo_profile_cache")
os.makedirs(PROFILE_DIR, exist_ok=True)
PROFILE_URI = "file:///" + PROFILE_DIR.replace("\\", "/")
SUITE_FILE = os.path.join(BASE_DIR, "suite.json")

def _execute_callable(path: str):
    module_name, func_name = path.rsplit(".", 1)
    mod = importlib.import_module(module_name)
    fn = getattr(mod, func_name)
    return fn()

def _resolve_payload_system(reports):
    systems = []
    for report in reports:
        system = getattr(report, "System", "")
        if system and system not in systems:
            systems.append(system)

    if not systems:
        return "Flexo Scanner"
    if len(systems) == 1:
        return systems[0]
    return " / ".join(systems)

_lo_checked = False
def _lo_preflight(log):
    global _lo_checked
    if _lo_checked:
        return
    if not os.path.isfile(RUNTIME_SOFFICE):
        raise FileNotFoundError(
            f"No se encontró soffice.exe en:\n {RUNTIME_SOFFICE}\n"
            f"Debes mover la portable COMPLETA a:\n {RUNTIME_LO_DIR}"
        )
    try:
        log("Preflight LO (perfil persistente): " + RUNTIME_SOFFICE)
        pre_args = [
            f"-env:UserInstallation={PROFILE_URI}",
            "--headless", "--nologo", "--nodefault",
            "--nofirststartwizard", "--nolockcheck", "--norestore",
            "--version"
        ]
        completed = subprocess.run(
            [RUNTIME_SOFFICE, *pre_args],
            text=True, capture_output=True,
            cwd=os.path.dirname(RUNTIME_SOFFICE)
        )
        if completed.returncode != 0:
            raise RuntimeError(
                "LibreOffice --version devolvió código "
                f"{completed.returncode}\nSTDOUT:\n{completed.stdout}\nSTDERR:\n{completed.stderr}"
            )
        _lo_checked = True
        log("LO OK (perfil listo): " + (completed.stdout.strip() or "version impresa"))
    except Exception as e:
        raise RuntimeError(f"Fallo preflight LO: {e!r}")

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flexo Scanner • Test Manager")
        self.geometry("880x560")
        self.configure(bg="#1E1E1E")
        self._build_style()
        self._build_ui()
        self.log_q = queue.Queue()
        self.last_docx = None

    def _build_style(self):
        s = ttk.Style(self)
        s.theme_use("clam")
        s.configure(".", background="#1E1E1E", foreground="#FFFFFF", fieldbackground="#2B2B2B")
        s.configure("TLabel", font=("Segoe UI", 11))
        s.configure("Header.TLabel", font=("Segoe UI", 14, "bold"))
        s.configure("TButton", font=("Segoe UI", 10), padding=8)
        s.configure("Card.TLabelframe", background="#252526", foreground="#FFFFFF")
        s.configure("Card.TLabelframe.Label", font=("Segoe UI", 12, "bold"))
        s.configure("Treeview", background="#232323", fieldbackground="#232323", foreground="#E6E6E6")
        s.map("TButton",
              foreground=[("disabled", "#999")],
              background=[("active", "#0B5FFF")])

    def _build_ui(self):
        ttk.Label(self, text="Ejecutor de Pruebas • Flexo Scanner", style="Header.TLabel").pack(anchor="w", padx=16, pady=(16, 8))
        main = ttk.Frame(self)
        main.pack(fill="both", expand=True, padx=16, pady=8)

        left = ttk.Labelframe(main, text="Pruebas disponibles", style="Card.TLabelframe")
        left.pack(side="left", fill="both", expand=True, padx=(0,8), pady=0)
        self.tree = ttk.Treeview(left, columns=("id",), show="tree", selectmode="extended")
        self.tree.pack(fill="both", expand=True, padx=8, pady=8)

        self._id_to_path = {}
        for area, items in TESTS.items():
            parent = self.tree.insert("", "end", text=area, open=True)
            self._add_test_nodes(parent, items)

        btns_left = ttk.Frame(left)
        btns_left.pack(fill="x", padx=8, pady=(0,8))
        ttk.Button(btns_left, text="Marcar seleccionados", command=self._mark_selected).pack(side="left", padx=4)
        ttk.Button(btns_left, text="Desmarcar seleccionados", command=self._unmark_selected).pack(side="left", padx=4)
        ttk.Button(btns_left, text="Marcar todo", command=self._mark_all).pack(side="left", padx=4)
        ttk.Button(btns_left, text="Desmarcar todo", command=self._unmark_all).pack(side="left", padx=4)

        right = ttk.Labelframe(main, text="Acciones", style="Card.TLabelframe")
        right.pack(side="left", fill="both", expand=True, padx=(8,0), pady=0)
        ttk.Button(right, text="▶ Ejecutar selección de pruebas", command=self._run_batch).pack(fill="x", padx=12, pady=(12,8))
        ttk.Button(right, text="▶ Ejecutar prueba destacada", command=self._run_single).pack(fill="x", padx=12, pady=8)
        ttk.Separator(right).pack(fill="x", padx=12, pady=8)
        ttk.Button(right, text="📁 Abrir carpeta de documentos", command=self._open_reports_dir).pack(fill="x", padx=12, pady=8)
        ttk.Button(right, text="📄 Abrir último documento", command=self._open_last_docx).pack(fill="x", padx=12, pady=8)
        ttk.Separator(right).pack(fill="x", padx=12, pady=8)
        ttk.Button(right, text="📖 Generar Manual de Usuario - Flexo Scanner", command=self._generate_manual).pack(fill="x", padx=12, pady=8)

        log_box = ttk.Labelframe(self, text="Salida", style="Card.TLabelframe")
        log_box.pack(fill="both", expand=False, padx=16, pady=(8,16))
        self.txt = tk.Text(log_box, height=10, bg="#1E1E1E", fg="#E6E6E6", insertbackground="#FFFFFF", font=("Consolas", 10))
        self.txt.pack(fill="both", expand=True, padx=8, pady=8)

        self.after(120, self._pump_logs)
        self.tree.bind("<Double-1>", self._toggle_item)

    def _add_test_nodes(self, parent, node):
        if isinstance(node, dict):
            for label, child in node.items():
                group = self.tree.insert(parent, "end", text=label, open=True)
                self._add_test_nodes(group, child)
            return

        for nice, path in node:
            iid = self.tree.insert(parent, "end", text=f"☐ {nice}")
            self._id_to_path[iid] = path

    def _current_leafs(self):
        leafs = []
        for iid, path in self._id_to_path.items():
            text = self.tree.item(iid, "text") or ""
            if text.startswith("☐ ") or text.startswith("☑ "):
                leafs.append((iid, text))
        return leafs

    def _toggle_item(self, evt=None):
        iid = self.tree.identify_row(evt.y)
        if iid in self._id_to_path:
            text = self.tree.item(iid, "text")
            self.tree.item(iid, text=("☑ " + text[2:]) if text.startswith("☐ ") else ("☐ " + text[2:]))

    def _mark_selected(self):
        for iid in self.tree.selection():
            if iid in self._id_to_path:
                t = self.tree.item(iid, "text")
                if t.startswith("☐ "):
                    self.tree.item(iid, text="☑ " + t[2:])

    def _unmark_selected(self):
        for iid in self.tree.selection():
            if iid in self._id_to_path:
                t = self.tree.item(iid, "text")
                if t.startswith("☑ "):
                    self.tree.item(iid, text="☐ " + t[2:])

    def _mark_all(self):
        for iid, _ in self._id_to_path.items():
            t = self.tree.item(iid, "text")
            if t.startswith("☐ "):
                self.tree.item(iid, text="☑ " + t[2:])

    def _unmark_all(self):
        for iid, _ in self._id_to_path.items():
            t = self.tree.item(iid, "text")
            if t.startswith("☑ "):
                self.tree.item(iid, text="☐ " + t[2:])

    def _selected_paths(self):
        return [self._id_to_path[iid] for iid in self._id_to_path if self.tree.item(iid, "text").startswith("☑ ")]

    def _log(self, msg):
        self.log_q.put(str(msg))

    def _pump_logs(self):
        try:
            while True:
                line = self.log_q.get_nowait()
                self.txt.insert("end", line + "\n")
                self.txt.see("end")
        except queue.Empty:
            pass
        self.after(120, self._pump_logs)

    def _run_single(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Info", "Selecciona una prueba en el árbol (clic).")
            return
        iid = sel[0]
        if iid not in self._id_to_path:
            messagebox.showinfo("Info", "Selecciona una prueba (no un grupo).")
            return
        path = self._id_to_path[iid]
        self._run_in_background([path])

    def _run_batch(self):
        paths = self._selected_paths()
        if not paths:
            messagebox.showinfo("Info", "Marca al menos una prueba (☑).")
            return
        self._run_in_background(paths)

    def _run_in_background(self, paths):
        self._log(f"Ejecutando: {paths}")
        for lf in [c for c in self.winfo_children() if isinstance(c, ttk.Labelframe)]:
            for child in lf.winfo_children():
                if isinstance(child, ttk.Button):
                    child.configure(state="disabled")
        t = threading.Thread(target=self._worker, args=(paths,))
        t.daemon = True
        t.start()

    def _worker(self, paths):
        try:
            reports = []
            for p in paths:
                self._log(f"→ {p}")
                r = _execute_callable(p)
                reports.append(r)
            docx_path = self._generate_via_published_runner(reports)
            self.last_docx = docx_path
        except Exception as e:
            self._log(f"Error: {e!r}")
        finally:
            self.after(0, self._enable_buttons)

    def _enable_buttons(self):
        for lf in [c for c in self.winfo_children() if isinstance(c, ttk.Labelframe)]:
            for child in lf.winfo_children():
                if isinstance(child, ttk.Button):
                    child.configure(state="normal")

    def _generate_via_published_runner(self, reports):

        # 🔥🔥🔥 NUEVO: Carpeta REAL donde se están guardando las imágenes
        if not os.path.isfile(RUNNER_EXE):
            raise FileNotFoundError(
                f"No existe runner publicado: {RUNNER_EXE}\n"
                f"Ejecuta: dotnet publish Tests/ReportRunner/ReportRunner.csproj -c Release -o publish"
            )
        if not os.path.isfile(FRX_PATH):
            raise FileNotFoundError(f"No existe plantilla FRX publicada: {FRX_PATH}")

        os.makedirs(TMP_DIR, exist_ok=True)
        os.makedirs(REPORTS_DIR, exist_ok=True)

        payload = {
            "System": _resolve_payload_system(reports),
            "Environment": "Pruebas",
            "Ticket": "N/A",
            "Attempt": "1",
            "Tester": "Kevin Kaleth Leon Hernández",
            "Applicant": "Sosleny Paola Avila Bravo",
            "Data": []
        }

        for r in reports:
            try:
                payload["Data"].append(vars(r))
            except Exception:
                payload["Data"].append(r)

        json_path = os.path.join(TMP_DIR, "report_payload.json")
        with open(json_path, "w", encoding="utf8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2, default=str)

        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        docx_out = os.path.join(REPORTS_DIR, f"TestReport_{ts}.docx")
        cmd = [RUNNER_EXE, FRX_PATH, json_path, docx_out]

        env_direct = os.environ.copy()
        env_direct.pop("LIBREOFFICE_PATH", None)

        self._log(f"Runner (DOCX directo):\n {cmd[0]}\nArgs:\n {cmd[1:]}")

        completed = subprocess.run(cmd, text=True, capture_output=True, env=env_direct)
        if completed.stdout:
            self._log("STDOUT:\n" + completed.stdout)
        if completed.stderr:
            self._log("STDERR:\n" + completed.stderr)

        # ---------------- ÉXITO DIRECTO ----------------
        if completed.returncode == 0 and os.path.isfile(docx_out):

            # 🔥 BORRAR carpeta REAL donde están las imágenes
            clear_screenshot_dir(BASE_DIR)

            return docx_out

        # -------------- Fallback LibreOffice --------------
        self._log("Intento fallback con LibreOffice...")
        _lo_preflight(self._log)
        env_lo = os.environ.copy()
        env_lo["LIBREOFFICE_PATH"] = RUNTIME_LO_DIR
        self._log(
            f"Runner (con LO):\n {cmd[0]}\nArgs:\n {cmd[1:]}\n"
            f"LIBREOFFICE_PATH:\n {env_lo['LIBREOFFICE_PATH']}"
        )
        completed2 = subprocess.run(cmd, text=True, capture_output=True, env=env_lo)
        if completed2.stdout:
            self._log("STDOUT (LO):\n" + completed2.stdout)
        if completed2.stderr:
            self._log("STDERR (LO):\n" + completed2.stderr)
        if completed2.returncode != 0 or not os.path.isfile(docx_out):
            base = os.path.splitext(docx_out)[0]
            pistas = []
            for suf in (".cmd.txt", ".out.txt", ".err.txt"):
                p = base + "_lo" + suf
                if os.path.isfile(p):
                    pistas.append(p)
            pistas_str = ("\n " + "\n ".join(pistas)) if pistas else " (sin logs)"
            rc = completed2.returncode
            raise FileNotFoundError(
                f"Fallo generando DOCX (rc={rc}). No se encontró {docx_out}.{pistas_str}"
            )

        clear_screenshot_dir(BASE_DIR)

        return docx_out

    def _save_suite(self):
        paths = self._selected_paths()
        if not paths:
            messagebox.showinfo("Info", "Marca al menos una prueba para guardar una suite.")
            return
        with open(SUITE_FILE, "w", encoding="utf8") as f:
            json.dump(paths, f, indent=2, ensure_ascii=False)
        messagebox.showinfo("OK", f"Suite guardada en {SUITE_FILE}")

    def _load_suite(self):
        try:
            with open(SUITE_FILE, "r", encoding="utf8") as f:
                paths = set(json.load(f))
        except Exception:
            messagebox.showwarning("Atención", "No se pudo cargar suite.json")
            return
        self._unmark_all()
        for iid, path in self._id_to_path.items():
            if path in paths:
                t = self.tree.item(iid, "text")
                if t.startswith("☐ "):
                    self.tree.item(iid, text="☑ " + t[2:])
        messagebox.showinfo("OK", "Suite aplicada.")

    def _generate_manual(self):
        self._log("Iniciando generación de Manual de Usuario - Flexo Scanner...")
        for lf in [c for c in self.winfo_children() if isinstance(c, ttk.Labelframe)]:
            for child in lf.winfo_children():
                if isinstance(child, ttk.Button):
                    child.configure(state="disabled")
        t = threading.Thread(target=self._manual_worker)
        t.daemon = True
        t.start()

    def _generate_manual_nuosi_admin(self):
        self._log("Iniciando generación de Manual de Usuario - NUOSI ADMIN...")
        for lf in [c for c in self.winfo_children() if isinstance(c, ttk.Labelframe)]:
            for child in lf.winfo_children():
                if isinstance(child, ttk.Button):
                    child.configure(state="disabled")
        t = threading.Thread(target=self._manual_worker_nuosi_admin)
        t.daemon = True
        t.start()

    def _manual_worker(self):
        try:
            from Tests.Core.UserManualGenerator import generate_user_manual
            self._log("Recopilando información del sistema...")
            out_path = generate_user_manual(output_dir=REPORTS_DIR)
            self._log(f"Manual generado: {out_path}")
            try:
                import os as _os
                _os.startfile(out_path)
            except Exception:
                pass
        except Exception as e:
            self._log(f"Error generando manual: {e!r}")
        finally:
            self.after(0, self._enable_buttons)


    def _open_reports_dir(self):
        os.makedirs(REPORTS_DIR, exist_ok=True)
        try:
            os.startfile(REPORTS_DIR)
        except Exception:
            webbrowser.open(f"file:///{REPORTS_DIR}")

    def _open_last_docx(self):
        if not os.path.isdir(REPORTS_DIR):
            messagebox.showinfo("Info", "Aún no hay reportes.")
            return
        files = [os.path.join(REPORTS_DIR, f) for f in os.listdir(REPORTS_DIR) if f.lower().endswith(".docx")]
        if not files:
            messagebox.showinfo("Info", "Aún no hay reportes DOCX.")
            return
        files.sort(key=os.path.getmtime, reverse=True)
        try:
            os.startfile(files[0])
        except Exception:
            webbrowser.open(f"file:///{files[0]}")

def run_gui():
    App().mainloop()

if __name__ == "__main__":
    run_gui()