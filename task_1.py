time_string = '1h 45m,360s,25m,30m 120s,2h 60s'

minutes_sum = 0

for interval in time_string.split(','):
    for value in interval.split():
        if 'h' in value:
            hours = int(value.replace('h', ''))
            minutes_sum += hours * 60
        elif 'm' in value:
            minutes = int(value.replace('m', ''))
            minutes_sum += minutes
        elif 's' in value:
            seconds = int(value.replace('s', ''))
            minutes_sum += seconds / 60
        

print(minutes_sum)