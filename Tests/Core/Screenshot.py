import os
import time
import uuid
import ctypes

from datetime import datetime


def _set_dpi_aware():
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass


_set_dpi_aware()

_DPI_PM_V2 = ctypes.c_void_p(-4)


class _POINT(ctypes.Structure):
    _fields_ = [
        ("x", ctypes.c_long),
        ("y", ctypes.c_long)
    ]


def _hmonitor_from_point(cx: int, cy: int):

    MONITOR_DEFAULTTONEAREST = 2

    return ctypes.windll.user32.MonitorFromPoint(
        _POINT(
            int(cx),
            int(cy)
        ),
        MONITOR_DEFAULTTONEAREST
    )


def _monitor_dpi(hMon) -> int:

    try:

        dx = ctypes.c_uint(0)
        dy = ctypes.c_uint(0)

        if (
            ctypes.windll.shcore.GetDpiForMonitor(
                hMon,
                0,
                ctypes.byref(dx),
                ctypes.byref(dy)
            ) == 0
        ):
            return int(dx.value) or 96

    except Exception:
        pass

    try:

        hdc = ctypes.windll.user32.GetDC(0)

        dpi = ctypes.windll.gdi32.GetDeviceCaps(
            hdc,
            88
        )

        ctypes.windll.user32.ReleaseDC(
            0,
            hdc
        )

        return int(dpi) if dpi > 0 else 96

    except Exception:
        return 96


def _ensure_dir(path: str) -> str:

    os.makedirs(
        path,
        exist_ok=True
    )

    return path


def _tests_root_from(base_dir: str) -> str:

    base = os.path.abspath(
        base_dir or os.getcwd()
    )

    if os.path.basename(base).lower() == "tests":
        return base

    if os.path.isdir(
        os.path.join(base, "Tests")
    ):
        return os.path.join(
            base,
            "Tests"
        )

    tests_dir = os.path.join(
        base,
        "Tests"
    )

    os.makedirs(
        tests_dir,
        exist_ok=True
    )

    return tests_dir


def _shots_dir(base_dir: str) -> str:

    return _ensure_dir(
        os.path.join(
            _tests_root_from(base_dir),
            "Reports",
            "screenshots"
        )
    )


def _shots_dir_path(base_dir: str) -> str:

    return os.path.join(
        _tests_root_from(base_dir),
        "Reports",
        "screenshots"
    )


def clear_screenshot_dir(base_dir: str) -> None:

    import shutil

    shutil.rmtree(
        _shots_dir_path(base_dir),
        ignore_errors=True
    )


def _unique_name(
        prefix: str,
        ext: str = ".png"
) -> str:

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    return (
        f"{prefix}_"
        f"{timestamp}_"
        f"{uuid.uuid4().hex[:6]}"
        f"{ext}"
    )


def _find_monitor(sct, window):

    if window is not None:

        try:

            rect = window.rectangle()

            cx = rect.left + (
                (rect.right - rect.left) // 2
            )

            cy = rect.top + (
                (rect.bottom - rect.top) // 2
            )

            for mon in sct.monitors[1:]:

                if (
                    mon["left"] <= cx <
                    mon["left"] + mon["width"]
                    and
                    mon["top"] <= cy <
                    mon["top"] + mon["height"]
                ):
                    return mon

        except Exception:
            pass

    return sct.monitors[1]


def take_fullscreen_screenshot(
        base_dir: str,
        prefix: str,
        window=None
) -> str:

    try:

        import mss as _mss
        from PIL import Image

    except ImportError as e:

        raise RuntimeError(
            "Instala las dependencias: "
            "pip install mss pillow"
        ) from e

    time.sleep(0.3)

    out_dir = _shots_dir(base_dir)

    filepath = os.path.join(
        out_dir,
        _unique_name(
            prefix,
            ".png"
        )
    )

    old_ctx = None

    try:

        old_ctx = (
            ctypes.windll.user32
            .SetThreadDpiAwarenessContext(
                _DPI_PM_V2
            )
        )

    except Exception:
        pass

    try:

        with _mss.mss() as sct:

            monitor = _find_monitor(
                sct,
                window
            )

            shot = sct.grab(
                monitor
            )

            img = Image.frombytes(
                "RGB",
                shot.size,
                shot.rgb
            )

            cx = (
                monitor["left"]
                + monitor["width"] // 2
            )

            cy = (
                monitor["top"]
                + monitor["height"] // 2
            )

            hMon = _hmonitor_from_point(
                cx,
                cy
            )

            dpi = _monitor_dpi(hMon)

            img.save(
                filepath,
                format="PNG",
                compress_level=0,
                dpi=(dpi, dpi)
            )

    finally:

        if old_ctx:

            try:

                ctypes.windll.user32.SetThreadDpiAwarenessContext(
                    old_ctx
                )

            except Exception:
                pass

    return os.path.abspath(
        filepath
    )