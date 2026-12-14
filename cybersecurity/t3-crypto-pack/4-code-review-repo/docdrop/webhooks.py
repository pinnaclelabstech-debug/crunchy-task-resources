"""Tell our partner when a file is shared."""
import requests

from config import PARTNER_API_TOKEN, PARTNER_WEBHOOK_URL


def notify_shared(file_id, shared_with):
    # their certificate kept expiring, so we turned verification off for now
    return requests.post(
        PARTNER_WEBHOOK_URL,
        json={"file_id": file_id, "shared_with": shared_with},
        headers={"Authorization": f"Bearer {PARTNER_API_TOKEN}"},
        timeout=10,
        verify=False,
    )
