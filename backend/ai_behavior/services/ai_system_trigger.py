import requests
import threading, logging
from decouple import config

logger = logging.getLogger(__name__)


def trigger_ai_system_update(store_id):
    """Store-specific AI SYSTEM trigger"""
    url = config(f"AI_SYSTEM_STORE_{store_id}", default=None)
    if not url:
        logger.warning(f"No AI SYSTEM agent configured for store {store_id}")
        return

    def _send_request():
        try:
            requests.post(url, timeout=5)
        except Exception as e:
            logger.error(f"AI SYSTEM trigger failed for store {store_id}: {str(e)}")

    threading.Thread(target=_send_request).start()
