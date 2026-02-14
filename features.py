def extract_features(match):
    return [
        match.get("rating_diff", 0),
        match.get("draw_rate", 0),
        match.get("volatility", 0),
        match.get("late_goal_freq", 0),
        match.get("momentum_score", 0),
    ]
