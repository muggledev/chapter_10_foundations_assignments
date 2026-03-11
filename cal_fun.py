# THIS IS MY WHILE IS LEAP YEAR ASSIGNMENT
# question = int(input("Which years were leap years after 1752 AD? Enter your guess:\n"))
# while True:
#     if question%4 == 0 and (question%100 != 0 or question%400 == 0):
#         print("True")
#         break
#     else:
#         print("False")
#         break


# THIS IS MY SUBMISSION
# def is_leap_year(year):
    
#     if year%4 == 0 and (year%100 != 0 or year%400 == 0):
#         return True
#     else:
#         return False
    
# print(is_leap_year(2000))


# ********Number 2 on the assignment***************
# PRINT MONTH CALENDAR ASSIGNMENT CODE
# txt = 'September 2021'
# print(f'{txt:^22}')
# print("\n S  M  T  W  T  F  S\n")
# print("         ", end = "")
# for i in range (1,31):
#     print(f"{i:>2} ", end ='')
#     if i ==4 or i ==11 or i ==18 or i == 25:
#         print('\n')
# print()


# This is my attempt

def print_month_calendar(month, year, start_day_of_week, days_in_month):
    print(f'{month + " " + year:^20}\n')
    day_list = ' S  M  T  W  T  F  S\n'
    print(day_list)

    print("   " * start_day_of_week, end = "")
    for i in range (1, days_in_month + 1):
        print(f"{i:>2} ", end ='')
        if (i+start_day_of_week)%7 == 0:
            print('\n')
    print()


print_month_calendar('May', '2018', 2, 31)



# ********THIS WAS STEPHANIE'S***********
# def print_month_calendar(month, year, start_day_of_week, days_in_month):
#     date = month + ' ' + str(year)
#     print(f'{date:^28}')
#     print("\n"f'{"S   M   T   W   T   F   S":^28}'"\n")
#     print("    " * start_day_of_week, end="")
#     for day in range(1, int(days_in_month) +1):
#         print(f"{day:>2}  ", end="")
#         if (day + start_day_of_week) % 7 == 0:
#             print("\n")
#     print()