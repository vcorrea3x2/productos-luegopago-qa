"""
Suite: Autenticación y Autorización — Endpoint de Productos
Autonautas QA Agent — LuegoPago Productos
"""
import pytest
from tests.shared.fixtures import api_client, simple_product_payload  # noqa: F401

ENDPOINT = "/products/v1/Product"


class TestRolesYPermisos:
    """TC-AUTH-001 al TC-AUTH-005"""

    def test_TC_AUTH_001_rol_seller_admin_puede_crear(
        self, api_client, simple_product_payload
    ):
        """Usuario con rol SellerAdmin debe poder crear productos."""
        import copy
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTH-001"
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code in (200, 201), (
            f"SellerAdmin debería poder crear productos. Status: {response.status_code}"
        )

    def test_TC_AUTH_002_header_sc_origen_qa(self, api_client, simple_product_payload):
        """SCOrigen: Qa debe ser aceptado por el entorno de QA."""
        import copy
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTH-002"
        headers = dict(api_client.headers)
        headers["SCOrigen"] = "Qa"
        response = api_client.post(ENDPOINT, json=payload, headers=headers)
        assert response.status_code in (200, 201)

    def test_TC_AUTH_003_sc_origen_invalido(self, api_client, simple_product_payload):
        """SCOrigen con valor no reconocido → debe rechazarse."""
        import copy
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTH-003"
        headers = dict(api_client.headers)
        headers["SCOrigen"] = "OrigenFalso"
        response = api_client.post(ENDPOINT, json=payload, headers=headers)
        assert response.status_code in (400, 401, 403)
