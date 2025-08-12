from decouple import config
import threading, requests
import logging

logger = logging.getLogger(__name__)


def trigger_ai_rag_update(store_id):
    """
    store_id er jonno shudhu tar AI agent ke trigger koro
    """
    # Get the agent URL for this store
    ai_rag_url = config(f"AI_RAG_STORE_{store_id}", default=None)
    if not ai_rag_url:
        logger.warning(f"No AI agent configured for store_id={store_id}")
        return

    def _send_request():
        try:
            requests.post(ai_rag_url, timeout=5)
        except Exception as e:
            logger.error(f"AI RAG trigger failed for store {store_id}: {str(e)}")

    threading.Thread(target=_send_request).start()
