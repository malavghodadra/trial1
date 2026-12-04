Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> import calendar
... 
... def fetch_month_calendar(year: int, month: int) -> str:
...     if not (1 <= month <= 12):
...         raise ValueError("Month must be between 1 and 12")
...     return calendar.month(year, month)
... 
... if __name__ == "__main__":
...     year = int(input("Enter year (e.g., 2026): "))
...     month = int(input("Enter month (1-12): "))
...     print(fetch_month_calendar(year, month))
...     
SyntaxError: multiple statements found while compiling a single statement
>>> [DEBUG ON]
>>> [DEBUG OFF]
