import pytest
import httpx
from config.environments import BASE_URL, SC_ORIGEN, BEARER_TOKEN, SKIP_ENCRYPTION_VECTOR


@pytest.fixture(scope="session")
def api_client():
    headers = {
        "Content-Type": "application/json",
        "SCOrigen": SC_ORIGEN,
        "Authorization": f"Bearer {BEARER_TOKEN}",
        "X-Skip-Encryption": SKIP_ENCRYPTION_VECTOR,
    }
    with httpx.Client(base_url=BASE_URL, headers=headers, timeout=30) as client:
        yield client


@pytest.fixture
def simple_product_payload():
    return {
        "name": "Producto QA Automatizado",
        "masterId": None,
        "description": "Producto creado por suite de pruebas automatizadas",
        "sku": "QA-AUTO-001",
        "measuringUnit": "Und",
        "stockQuantity": "20",
        "quantityPerShoppingCart": None,
        "QuantityPerShoppingCart": 15,
        "regularPrice": "50000.00",
        "vertical": 1,
        "isShippingIncluded": False,
        "pricePromotion": 0,
        "applyWarranty": False,
        "assumedValue": 0,
        "attributes": [],
        "averageRating": "",
        "backOrders": "",
        "catalogVisibility": True,
        "crossSellIds": [],
        "externalUrl": "",
        "id": "",
        "categoriesSearch": "",
        "checkTransport": False,
        "packageType": "",
        "purchaseNote": "",
        "shortDescription": "",
        "status": "publish",
        "stockStatus": "",
        "tags": [],
        "taxClass": "",
        "taxStatus": "",
        "type": "simple",
        "upsellIds": [],
        "productType": "",
        "taxes": [{"id": 4, "name": "Iva 2", "value": "19", "description": "Iva 19%"}],
        "maximumStock": "50",
        "minimumStock": "1",
        "productCost": "20000.00",
        "brands": [],
        "warehouses": [
            {
                "warehouseId": "470",
                "warehouseName": "Principal",
                "warehouseLocation": {
                    "address": "Cl. 78A #87-51",
                    "city": "Medellín",
                    "country": "Colombia",
                    "latitude": "6.2854869",
                    "longitude": "-75.589275",
                },
            }
        ],
        "isUsed": False,
        "IsUsed": False,
        "IsReconditioned": False,
        "categories": [{"id": 17990, "name": "Camisetas", "slug": "Camisetas"}],
        "images": [
            {
                "id": "",
                "name": "test-image.jpg",
                "src": "https://luegopago.blob.core.windows.net/temporary/202410013951papas de limón.jpg",
                "dateCreated": "2024-10-01T12:39:47.657Z",
                "dateModified": "2024-10-01T12:39:47.657Z",
                "alt": "test-image.jpg",
                "position": 0,
                "isValid": True,
            }
        ],
        "dimensions": {"length": "10", "width": "10", "height": "5", "weight": "0.5"},
        "promotions": [],
        "variations": [],
    }
