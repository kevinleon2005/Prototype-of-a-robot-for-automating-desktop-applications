import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGIN_DIR = os.path.join(BASE_DIR, "Login")
MANAGE_DIR = os.path.join(BASE_DIR, "Manage")
EXITENTRY_DIR = os.path.join(BASE_DIR, "EntryExit")
REPORT_DIR = os.path.join(BASE_DIR, "Report")

if LOGIN_DIR not in sys.path:
    sys.path.append(LOGIN_DIR)
from Tests.Tests.Login import build_driver, CFG

if MANAGE_DIR not in sys.path:
    sys.path.append(MANAGE_DIR)
from Tests.Tests.Manage import build_driver, CFG

if EXITENTRY_DIR not in sys.path:
    sys.path.append(EXITENTRY_DIR)
from Tests.Tests.EntryExit import build_driver, CFG

# if REPORT_DIR not in sys.path:
#     sys.path.append(REPORT_DIR)
# from Tests.Tests.Report import build_driver, CFG

def get_driver_clean():
    driver = build_driver()
    driver.get(CFG["base_url"])
    return driver