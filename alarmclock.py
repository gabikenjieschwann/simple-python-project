import time
from datetime import datetime, timedelta

print("=== ALARM CLOCK (AM / PM, PH TIME FIXED) ===")

hour = int(input("Enter hour (1–12): "))
minute = int(input("Enter minute (0–59): "))
ampm = input("Enter AM or PM: ").strip().upper()

# Convert to 24-hour format
if ampm == "PM" and hour != 12:
    hour += 12
elif ampm == "AM" and hour == 12:
    hour = 0

print("\nAlarm set. Waiting...\n")

while True:
    # Get UTC time and add 8 hours for PH timezone
    now = datetime.utcnow() + timedelta(hours=8)
    current_hour = now.hour
    current_minute = now.minute
    current_second = now.second

    display_hour = current_hour % 12 or 12
    display_ampm = "AM" if current_hour < 12 else "PM"

    # Print on same line
    print(f"\rCurrent time: {display_hour:02d}:{current_minute:02d}:{current_second:02d} {display_ampm}", end="", flush=True)

    # Alarm trigger
    if current_hour == hour and current_minute == minute:
        print("\n\nWAKE UP!")
        for _ in range(10):
            print("\a", end="", flush=True)
            time.sleep(1)
        break

    time.sleep(1)