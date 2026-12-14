"""DocDrop configuration."""

DEBUG = True
SECRET_KEY = "docdrop-dev-secret-please-change"
UPLOAD_DIR = "/srv/docdrop/uploads"
DATABASE_URL = "postgresql://docdrop:Docdrop%402025@db.internal:5432/docdrop"

# Webhook partner (sends "file shared" notifications)
PARTNER_WEBHOOK_URL = "https://hooks.partner.example.com/docdrop"
PARTNER_API_TOKEN = "ptk_prod_9QdX7b1e0a2d4c8f6e3a5b7d9c1e"
