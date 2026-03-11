# ****THIS WAS MY PRINT MONTH CALENDER******

# print()
# print(f'{"September 2021":^20}')
# print ()

# for i in ("SMTWTFS"):
#     print(f'{i:>3}', end="")
# print('\n')

# for i in range(1,4):
#     print(f'{" ":>3}', end="")

# for i in range(1,31):
#     print(f'{i:>2} ', end ="")
#     if i ==4 or i ==11 or i ==18 or i == 25:
#         print('\n')
# print()


# *******THIS WAS MY IS LEAP YEAR********

# question = int(input("Which years were leap years after 1752 AD? Enter your guess:\n"))
# while True:
#     if question%4 == 0 and (question%100 != 0 or question%400 == 0):
#         print("True")
#         break
#     else:
#         print("False")
#         break


# *********THIS IS MICHAEL'S HELP TO GET STARTED**********
# ********AND MY ASSIGNMENT SUBMISSION****************

def get_starting_day_of_week(month, year):
    t = [0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4]
    if month < 3:
        year -= 1
    return (year + int(year / 4) - int(year / 100) + int(year / 400) +
                t[month - 1] + 1) % 7
    
def get_days_in_month(month, year):
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month in [2]:
        if is_leap_year(year):
            return 29
        else:
            return 28

def is_leap_year(year):
    if year%4 == 0 and (year%100 != 0 or year%400 == 0):
        return True
    else:
        return False

def print_month_calendar(month, year, start_day_of_week, days_in_month):

    print(f'{month + " " + str(year):^20}\n')
    
    day_list = ' S  M  T  W  T  F  S\n'
    print(day_list)

    print("   " * start_day_of_week, end = "")
    for i in range (1, days_in_month + 1):
        print(f"{i:>2} ", end ='')
        if (i+start_day_of_week)%7 == 0:
            print('\n')
    print()


month = int(input("\nEnter a numeric month (1-12):\n"))
year = int(input("\nEnter a year after 1970:\n"))
start_day_of_week = get_starting_day_of_week(month, year)
days_of_month = get_days_in_month(month, year)
named_month_calendar = [None, "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
new_named_month = named_month_calendar[month]

print_month_calendar(new_named_month, year, start_day_of_week, days_of_month)


