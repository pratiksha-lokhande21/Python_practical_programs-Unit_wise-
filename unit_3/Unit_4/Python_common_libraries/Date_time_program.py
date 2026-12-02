import datetime

now = datetime.datetime.now()

print("Current Date:", now.date())
print("Current Time:", now.time())
print("Day:", now.day)
print("Month:", now.month)
print("Year:", now.year)

d1 = datetime.date(2026, 1, 1)
d2 = datetime.date(2026, 12, 31)

print("Date Difference:", d2 - d1)