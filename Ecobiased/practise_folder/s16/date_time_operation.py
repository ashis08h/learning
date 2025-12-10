from datetime import datetime, date, timedelta


# get current date and time
now = datetime.now()
print("current date and time", now)
print("current date", now.date())
print("current time", now.time())

# compare with current date/time

today = datetime.now()
given_datetime = datetime(2025, 10, 15)
print("given_datetime", given_datetime)

if given_datetime < today:
    print("given date is in past")
elif given_datetime > today:
    print("given date is in future")
else:
    print("given date is today")

# Add or subtract days, months, years.
# python datetime doesn't directly support months/years because months have variable lengths.
# but we can handle multiple ways.

# add or subtract using timedelta
today = datetime.now()
future_day = today + timedelta(days=10)
past_day = today - timedelta(days=10)

print("future_day", future_day)
print("past_day", past_day)

# add or subtract hours, minutes, seconds
new_time = today + timedelta(hours=5, minutes=30)
print(f"5 hr 30", new_time)

from datetime import time


datepart = datetime(2025, 10, 6)
time_part = time(15, 30, 0)

combine = datetime.combine(datepart, time_part)
print("combine", combine)

today = datetime.now()
formatted_time = today.strftime("%Y-%m-%d %H:%M:%S")
print(formatted_time)

# converting string into datetime

date_str = "2025-10-16 17:50:35"
parsed = datetime.strptime(date_str, "%Y-%m-%d %H:%M:%S")
print(parsed)

# get date difference

d1 = datetime(2025, 10, 16)
d2 = datetime(2025, 8, 1)

date_diff = d1 - d2

print("difference in days", date_diff.days)

# check if date is expired or not

given_date = datetime(2025, 11, 12)
if today > given_date:
    print("expired")
else:
    print("not expired")

# get start and end of a day

today = datetime.now()

start_of_day = datetime(today.year, today.month, today.day, 0, 0, 0)
end_of_day = datetime(today.year, today.month, today.day, 23, 59, 59)
print("start_of_day", start_of_day)
print("end_of_day", end_of_day)

# calculate the age duration between dates

dob = date(1995, 12, 30)
today = date.today()

age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
print("Age", age)

# get first day of current month

today = date.today()
first_day = today.replace(day=1)
print("first_day", first_day)

# get first day of a particular month

year = 2025
month = 11

first_day = date(year, month, 1)
print("first_day", first_day)

# get weekday name

today = date.today()
week_name = today.strftime("%A")
short_week_name = today.strftime("%a")
print("week_name", week_name)
print("short_week_name", short_week_name)
month_name = today.strftime("%B")
short_month_name = today.strftime("%b")
print("month_name", month_name)
print("short_month_name", short_month_name)
year_4_digit = today.strftime("%Y")
year_2_digit = today.strftime("%y")
print("year_4_digit", year_4_digit)
print("year_2_digit", year_2_digit)



