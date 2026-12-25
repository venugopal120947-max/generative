"""Separate held-out evaluation messages; do not use for tuning the mock rules."""
from main import route_message

HELD_OUT_TESTS = [
    ("The lab's gas smell is making people uncomfortable.", "laboratory"),
    ("Could someone explain the grading rubric for database systems?", "academic"),
    ("My enrollment confirmation letter has the wrong spelling.", "administrative"),
    ("I get a 403 error when opening the learning management system.", "technical"),
    ("Please tell me how to submit my project report.", "academic"),
    ("The payment page freezes before generating my fee receipt.", "administrative"),
    ("The lab computer cannot detect the connected sensor.", "laboratory"),
    ("My campus account cannot connect to eduroam.", "technical"),
]

def run_held_out():
    passed = 0
    print("HELD-OUT TEST RESULTS")
    for index, (message, expected) in enumerate(HELD_OUT_TESTS, start=1):
        actual = route_message(message)["category"]
        ok = actual == expected
        passed += int(ok)
        print(f"{index:02d}. {'PASS' if ok else 'FAIL'} expected={expected} actual={actual} | {message}")
    print(f"\nRESULT: {passed}/{len(HELD_OUT_TESTS)} passed")
    return passed, len(HELD_OUT_TESTS)

if __name__ == "__main__":
    run_held_out()
