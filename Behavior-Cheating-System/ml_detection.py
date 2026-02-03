def calculate_trust_score(t_dev, f_dev, a_dev):
    w1, w2, w3 = 0.4, 0.3, 0.3
    deviation = (w1*t_dev) + (w2*f_dev) + (w3*a_dev)
    trust_score = 1 - deviation
    return round(trust_score, 2)
