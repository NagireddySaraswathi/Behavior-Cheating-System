focus_loss_count = 0

def focus_lost():
    global focus_loss_count
    focus_loss_count += 1

def get_focus_deviation(baseline_focus):
    if focus_loss_count > baseline_focus * 2:
        return 1
    return 0
