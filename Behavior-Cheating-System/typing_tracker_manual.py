import time

key_times = []

def record_keypress():
    key_times.append(time.time())

def typing_deviation(baseline_speed):
    if len(key_times) < 2:
        return 0

    intervals = [
        key_times[i+1] - key_times[i]
        for i in range(len(key_times)-1)
    ]

    avg_interval = sum(intervals) / len(intervals)
    current_speed = 60 / avg_interval

    if current_speed > baseline_speed * 1.7:
        return 1
    return 0
