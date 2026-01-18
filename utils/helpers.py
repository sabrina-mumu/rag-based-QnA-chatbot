def distance_to_percent(distance):
    score = max(0, min(100, round((1 - distance / 2) * 100)))
    return score
