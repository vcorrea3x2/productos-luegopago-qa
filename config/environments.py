import os

ENVIRONMENTS = {
    "qa": {
        "base_url": "https://api-co-nop-internal.sistecreditocloud.com",
        "sc_origen": "Qa",
        "seller_id": "1044",
        "warehouse_id": "470",
    }
}

ENV = os.getenv("TEST_ENV", "qa")
BASE_URL = ENVIRONMENTS[ENV]["base_url"]
SC_ORIGEN = ENVIRONMENTS[ENV]["sc_origen"]
SELLER_ID = ENVIRONMENTS[ENV]["seller_id"]
WAREHOUSE_ID = ENVIRONMENTS[ENV]["warehouse_id"]

# Auth — set via environment variables or CI secrets, never hardcoded
BEARER_TOKEN = os.getenv("LUEGOPAGO_BEARER_TOKEN", "")
SKIP_ENCRYPTION_VECTOR = os.getenv("LUEGOPAGO_VECTOR", "")
