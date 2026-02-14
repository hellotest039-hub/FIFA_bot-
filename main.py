# ===============================
# ChristusTips - main.py
# ===============================

import logging

# -------- CONFIG LOGS --------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def main():
    logger.info("🚀 ChristusTips starting...")

    # -------- IMPORTS INTERNES --------
    try:
        from scraper.xbet_scraper import XbetScraper
        from utils.match_selector import select_matches
        from ml.trainer import train_model
        from ml.predictor import predict_matches
    except Exception as e:
        logger.error(f"❌ Import error: {e}")
        raise

    # -------- SCRAPING --------
    try:
        scraper = XbetScraper()
        matches = scraper.get_matches()
        logger.info(f"✅ {len(matches)} matchs récupérés")
    except Exception as e:
        logger.error(f"❌ Scraper error: {e}")
        return

    if not matches:
        logger.warning("⚠️ Aucun match détecté")
        return

    # -------- MATCH SELECTION --------
    try:
        selected_matches = select_matches(matches)
        logger.info(f"🎯 {len(selected_matches)} matchs sélectionnés")
    except Exception as e:
        logger.error(f"❌ Match selection error: {e}")
        return

    if not selected_matches:
        logger.warning("⚠️ Aucun match retenu après filtrage")
        return

    # -------- ML TRAINING --------
    try:
        model = train_model()
        logger.info("🤖 Modèle ML prêt")
    except Exception as e:
        logger.error(f"❌ Training error: {e}")
        return

    # -------- PREDICTIONS --------
    try:
        predictions = predict_matches(model, selected_matches)
    except Exception as e:
        logger.error(f"❌ Prediction error: {e}")
        return

    # -------- OUTPUT --------
    logger.info("📊 PRÉDICTIONS FINALES :")
    for p in predictions:
        logger.info(p)

    logger.info("✅ ChristusTips terminé avec succès")


# -------- ENTRY POINT --------
if __name__ == "__main__":
    main()
    
