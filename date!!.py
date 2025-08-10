time_parts = s.split(':')
    hour = int(time_parts[0])
    minutes = time_parts[1]
    seconds = time_parts[2][:-2]
    meridiem = time_parts[2][-2:]
