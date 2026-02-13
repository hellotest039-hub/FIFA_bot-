# scraper/normalizer.py
def normalize_xbet(match):
    """
    Transforme les données 1XBET en format uniforme pour ML + match selector.
    """
    return {
        "teams": match["teams"],
        "markets": match["markets"],
        "history": [],  # Historique futur pour ML
        "volatility": match.get("volatility", 0.5),
        "importance": match.get("importance", 0.5),
        "source": match.get("source", "1xbet")
    }
