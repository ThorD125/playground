"""Prints all dates in a years"""

M = 1
MONTHS = 12
DAYS_FEBRUARI = 29
DAYS_SHORT = 30
DAYS_LONG = 31
MONTH_TO_CHANGE_DAYS = 8

while M <= MONTHS:
    DAYS = 1

    if M==2:
        DAYS_OF_MONTH=DAYS_FEBRUARI

    elif ((M%2==1) and (M >= MONTH_TO_CHANGE_DAYS)):
        DAYS_OF_MONTH = DAYS_SHORT
    elif ((M%2==1) and (M < MONTH_TO_CHANGE_DAYS)) or (M >= MONTH_TO_CHANGE_DAYS):
        DAYS_OF_MONTH = DAYS_LONG
    else:
        DAYS_OF_MONTH = DAYS_SHORT

    while DAYS <= DAYS_OF_MONTH:
        print(f"{DAYS:02}-{M:02}")
        DAYS += 1
    M += 1
