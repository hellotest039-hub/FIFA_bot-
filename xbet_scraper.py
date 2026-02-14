from playwright.sync_api import sync_playwright

class XbetScraper:
    def __init__(self):
        self.matches = []

    def get_matches(self):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto("https://1xbet.com/en/line/Football/")
            
            # Exemple simple : à adapter selon le site
            # Scraper placeholder : retourne des matchs factices
            self.matches = [
                {"teams": "Team A vs Team B", "rating_diff": 5, "draw_rate": 0.3, "volatility": 0.2, "late_goal_freq":0.1, "momentum_score":0.5},
                {"teams": "Team C vs Team D", "rating_diff": 2, "draw_rate": 0.2, "volatility": 0.1, "late_goal_freq":0.05, "momentum_score":0.6}
            ]
            
            browser.close()
        return self.matches
