import datetime

current_datetime=datetime.datetime.now()




def print_details():
print('year', current_datetime.year)
print('month ', current_datetime.month)
print('day:', current_datetime.day)
print('hour', current_datetime.hour)
print('minutes', current_datetime.minute)
print('timezone', current_datetime.tzinfo)

def specific_date(year:int,month:int, day:int)->datetime.date:
    return datetime.date(year,month,day)


def main():

    print_details()
    print(current_datetime.date())
    print(current_datetime.time())
    print(specific_date(2008,11,23))


if __name__=='__main__':
    main()