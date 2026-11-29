### DateTime Handling ###

from datetime import datetime, timedelta

# 1. Get current time
now = datetime.now()
print(f"\nCurrent: {now}")

# 2. Format a date
formatted = now.strftime("%B %d, %Y")
print(f"\nFormatted: {formatted}")

# 3. Add 100 days
future_date = now + timedelta(days=100)
print(f"\n100 days from now: {future_date}")

