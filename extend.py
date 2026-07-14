
from datetime import datetime, timedelta
import subprocess
import random

# Set start date to day after last commit (2026-06-13) and end date to today
start = datetime(2026, 6, 14, 9, 0)  # Start at 9 AM
end = datetime(2026, 7, 14, 23, 0)   # End at 11 PM today

current = start

while current <= end:
    # Randomly decide if we commit on this day (80% chance, similar to contribute.py)
    if random.randint(0, 100) < 80:
        # Random number of commits per day (1-10, like contribute.py default)
        num_commits = random.randint(1, 10)
        # Generate random times for each commit on this day
        commit_times = []
        for _ in range(num_commits):
            hour = random.randint(9, 22)  # Between 9 AM and 10 PM
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            commit_time = current.replace(hour=hour, minute=minute, second=second)
            commit_times.append(commit_time)
        # Sort commit times so they are in order
        commit_times.sort()
        
        for commit_time in commit_times:
            with open("README.md", "a", encoding="utf-8") as f:
                f.write(f"Contribution: {commit_time:%Y-%m-%d %H:%M:%S}\n\n")
            
            subprocess.run(["git", "add", "README.md"], check=True)
            subprocess.run([
                "git",
                "commit",
                "-m",
                f"Contribution: {commit_time:%Y-%m-%d %H:%M:%S}",
                "--date",
                commit_time.strftime("%Y-%m-%d %H:%M:%S")
            ], check=True)
    
    # Move to next day
    current += timedelta(days=1)

print("Done")
