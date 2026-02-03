answer_changes = 0

def answer_changed():
    global answer_changes
    answer_changes += 1

def answer_change_deviation(baseline_changes):
    if answer_changes > baseline_changes * 2:
        return 1
    return 0
