def select_matches(matches):
    # Filtre simple : ne garde que les matchs avec données complètes
    selected = []
    for m in matches:
        if all(k in m for k in ["teams", "rating_diff", "draw_rate"]):
            selected.append(m)
    return selected
