# Manual Behavior-Based Cheating Detection System
# All values are entered manually for demonstration

print("---- Exam Behavior Input ----")

# Step 1: Collect manual inputs
typing_speed = float(input("Typing Speed (keys/sec): "))
answer_changes = int(input("Number of Answer Changes: "))
tab_switches = int(input("Number of Tab Switches: "))
time_spent = float(input("Time Spent (minutes): "))

# Step 2: Initialize cheating score
cheating_score = 0
reasons = []

# Step 3: Apply rules manually
if typing_speed > 7:
    cheating_score += 1
    reasons.append("Abnormally high typing speed")

if answer_changes > 5:
    cheating_score += 1
    reasons.append("Frequent answer changes")

if tab_switches > 3:
    cheating_score += 1
    reasons.append("Too many tab switches / focus losses")

if time_spent < 10:
    cheating_score += 1
    reasons.append("Very fast completion time")

# Step 4: Display results
print("\n---- Exam Behavior Report ----")
print(f"Typing Speed: {typing_speed}")
print(f"Answer Changes: {answer_changes}")
print(f"Tab Switches: {tab_switches}")
print(f"Time Spent: {time_spent} minutes")

print(f"\nCheating Score: {cheating_score}")
if reasons:
    print("⚠️ Suspicious Behavior Detected:")
    for r in reasons:
        print("-", r)
else:
    print("✅ Behavior appears normal")
