import json


def verify_pass():
    try:
        with open("pas.json", "r") as f:
            stored = json.load(f)
    except json.JSONDecodeError:
        return False
    except FileNotFoundError:
        return False

print (verify_pass())
