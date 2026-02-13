# scraper/xbet_scraper.py
from playwright.sync_api import sync_playwright

XBET_FIFA_URL = "https://1xbet.com/en/virtual-sports"

def fetch_xbet_fifa_matches():
    """
    Scrape les matchs FIFA virtuels 1XBET et leurs marchés disponibles.
    Retourne une liste de dicts normalisés.
    """
    matches = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(XBET_FIFA_URL, timeout=60000)
        page.wait_for_timeout(5000)

        # ⚠️ Sélecteurs à ajuster selon le HTML réel de 1XBET
        games = page.query_selector_all("div.game")
        for g in games:
            try:
                teams = g.query_selector(".teams").inner_text().split(" - ")
                market_elements = g.query_selector_all(".market")
                markets = []

                for me in market_elements:
                    options = me.query_selector_all(".option")
                    odds = {opt.get_attribute("data-name"): float(opt.inner_text()) for opt in options}
                    markets.append({
                        "name": me.query_selector(".market-name").inner_text(),
                        "odds": odds
                    })

                matches.append({
                    "teams": teams,
                    "markets": markets,
                    "volatility": 0.5,
                    "importance": 0.5,
                    "source": "1xbet"
                })
            except:
                continue
        browser.close()
    return matches
