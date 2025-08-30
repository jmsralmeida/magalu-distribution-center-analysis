from data_handler import normalize_data

def calculate_score(imob_cost, delivery_time, potential_consuption, weights):
    norm_cost = normalize_data(imob_cost, inverse=True)
    norm_time = normalize_data(delivery_time, inverse=True)
    norm_consuption = normalize_data(potential_consuption, inverse=False)

    scores = {}

    for city in imob_cost.keys():
        scores[city] = (
            weights['imob_cost'] * norm_cost[city] +
            weights['delivery_time'] * norm_time[city] +
            weights['potential_consuption'] * norm_consuption[city]
        )

    return scores