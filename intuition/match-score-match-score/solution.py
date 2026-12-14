def match(taste, movie):
    # taste: how much you like each genre [action, romance, horror, comedy]
    # movie: how much of each genre the movie has
    # return one number: how much you'll enjoy it
    enjoy = (movie[0]*taste[0] + movie[1] * taste[1] + movie[2] * taste[2] + movie[3] * taste[3])
    return enjoy
