def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    if not log:
        return 0.0
    count = 0
    for day in log:
        first,second = day
        if first == 1 and second == 1:
            count+=1
    return count/len(log)
