from datetime import date, datetime
import calendar

today = date.today()
now = datetime.now()

print("today date is", today)
print("\ncurrent date and time is", now)
print("\ndate components:", today.year, today.month, today.day)


print("\nAll months:")
for month in calendar.month_name[1:]:
    print(month)
