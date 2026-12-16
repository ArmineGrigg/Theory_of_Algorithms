
def finite_automaton(string):
    state = "q0"

    transitions = {
        "q0": {"0": "q0", "1": "q1"},
        "q1": {"0": "q0", "1": "q1"}
    }

    for symbol in string:
        if symbol not in ("0", "1"):
            return False

        state = transitions[state][symbol]

    return state == "q1"


word = input("Enter binary string: ")

if finite_automaton(word):
    print("Accepted")
else:
    print("Rejected")
