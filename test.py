import json


def verify_pass():
    error = []
    try:
        with open("pas.json", "r") as f:
            stored = json.load(f)
    except json.JSONDecodeError:
        error.append()
    except FileNotFoundError:
        return False

print (verify_pass())
