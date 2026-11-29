#Problem:
"""In a file called outdated.py, implement a program that prompts the user for a date, anno Domini, in month-day-year order, formatted like 9/8/1636 or September 8, 1636, wherein the month in the latter might be any of the values in the list below:

Then output that same date in YYYY-MM-DD format. If the user's input is not a valid date in either format, prompt the user again. Assume that every month has no more than 31 days; no need to validate whether a month has 28, 29, 30, or 31 days.
"""

#Solution:

l = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def main():
    y = do()
    print(y)


def do():
        while True:
            try:
                date = input("Date: ")
                date = date.strip().replace('"','')
                if date[0].isdigit():
                    date1 = date.split("/")
                    month =int( date1[0])
                    day = int(date1[1])
                    year = date1[2].zfill(4)
                    if 0<month<=12 and 0<day<=31:
                        return (f"{year}-{month:02}-{day:02}")
                    else:
                         continue


                elif date[0].isalpha():
                    if date[-6] != ",":
                         raise IndexError
                    else:
                        date2 = date.split()
                        month = date2[0]
                        for x in range(len(l)):
                            if l[x]==month:
                                month = x+1

                        day = date2[1].replace(",","")
                        day = int(day)
                        year = date2[2].zfill(4)
                        if 0<day<=31 and 0< month <=12:
                            return (f"{year}-{month:02}-{day:02}")
                        else:
                            continue

            except (ValueError , KeyError , IndexError):
                 continue


main()

