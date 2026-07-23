import json

SUITE_FILE = "suite.json"

def save_suite(test_list):
    with open(SUITE_FILE, "w") as f:
        json.dump(test_list, f, indent=2)

def load_suite():
    try:
        with open(SUITE_FILE) as f:
            return json.load(f)
    except:
        return []