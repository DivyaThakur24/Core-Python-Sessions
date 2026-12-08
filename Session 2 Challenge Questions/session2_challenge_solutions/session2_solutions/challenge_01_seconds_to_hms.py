# Session 2 Challenges, Challenge 1: Seconds to hours, minutes and seconds (Easy)
# Ask for a number of seconds (whole number). Convert it into hours, minutes and seconds using // and %.
# Run with: python challenge_01_seconds_to_hms.py

total_seconds = int(input("Seconds: "))
hours = total_seconds // 3600
remaining = total_seconds % 3600
minutes = remaining // 60
seconds = remaining % 60
print(f"{hours} hours {minutes} minutes {seconds} seconds")
