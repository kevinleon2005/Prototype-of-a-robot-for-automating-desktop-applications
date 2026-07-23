import psutil

def close_application(window):

    try:

        pid = window.element_info.process_id

        process = psutil.Process(pid)

        for child in process.children(
            recursive=True
        ):
            child.kill()

        process.kill()

    except Exception:
        pass