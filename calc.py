def grade(score):
    if score < 0 or score > 100:
        raise ValueError("Bal 0 ilə 100 arasında olmalıdır")

    limits = [(91, "A"), (81, "B"), (71, "C"), (61, "D"), (51, "E")]

    for limit, letter in limits:
        if score >= limit:
            return letter

    return "F"
