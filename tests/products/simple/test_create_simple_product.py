"""
Suite: Creación de Producto Simple
Endpoint: POST /products/v1/Product
Autonautas QA Agent — LuegoPago Productos
"""
import copy
import pytest
from tests.shared.fixtures import api_client, simple_product_payload  # noqa: F401

ENDPOINT = "/products/v1/Product"


class TestCreateSimpleProductHappyPath:
    """TC-PROD-001 al TC-PROD-005 — Flujos exitosos"""

    def test_TC_PROD_001_crear_producto_campos_minimos_requeridos(
        self, api_client, simple_product_payload
    ):
        """Crear producto simple con todos los campos requeridos válidos."""
        response = api_client.post(ENDPOINT, json=simple_product_payload)
        assert response.status_code in (200, 201), f"Esperado 200/201, obtenido {response.status_code}: {response.text}"
        body = response.json()
        assert body.get("id") or body.get("data", {}).get("id"), "Respuesta no incluye ID del producto creado"

    def test_TC_PROD_002_precio_promocion_menor_a_precio_regular(
        self, api_client, simple_product_payload
    ):
        """Producto con pricePromotion válido (menor que regularPrice)."""
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTO-002"
        payload["pricePromotion"] = 40000
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code in (200, 201)

    def test_TC_PROD_003_producto_sin_imagen(self, api_client, simple_product_payload):
        """Crear producto sin imágenes — debe ser válido si no es campo requerido."""
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTO-003"
        payload["images"] = []
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code in (200, 201, 400), "Respuesta inesperada sin imágenes"

    def test_TC_PROD_004_producto_sin_impuestos(self, api_client, simple_product_payload):
        """Crear producto con taxes vacío — verificar si es opcional."""
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTO-004"
        payload["taxes"] = []
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code in (200, 201, 400), "Respuesta inesperada sin taxes"

    def test_TC_PROD_005_nombre_con_caracteres_especiales(
        self, api_client, simple_product_payload
    ):
        """Nombre con caracteres especiales y acentos — debe aceptarse."""
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTO-005"
        payload["name"] = "Camisa Ñoña & Especial (100% algodón) — v2.0"
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code in (200, 201)


class TestCreateSimpleProductValidaciones:
    """TC-PROD-010 al TC-PROD-020 — Validaciones de campos requeridos"""

    def test_TC_PROD_010_sin_nombre(self, api_client, simple_product_payload):
        """Omitir nombre → debe retornar 400 con mensaje de error."""
        payload = copy.deepcopy(simple_product_payload)
        payload.pop("name")
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400, f"Esperado 400, obtenido {response.status_code}"

    def test_TC_PROD_011_nombre_vacio(self, api_client, simple_product_payload):
        """Nombre vacío string → debe retornar error de validación."""
        payload = copy.deepcopy(simple_product_payload)
        payload["name"] = ""
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400

    def test_TC_PROD_012_sin_sku(self, api_client, simple_product_payload):
        """Omitir SKU → debe retornar 400."""
        payload = copy.deepcopy(simple_product_payload)
        payload.pop("sku")
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400

    def test_TC_PROD_013_sku_vacio(self, api_client, simple_product_payload):
        """SKU vacío → debe retornar error de validación."""
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = ""
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400

    def test_TC_PROD_014_sin_warehouses(self, api_client, simple_product_payload):
        """Sin bodegas → debe retornar error de validación."""
        payload = copy.deepcopy(simple_product_payload)
        payload["warehouses"] = []
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400

    def test_TC_PROD_015_sin_categorias(self, api_client, simple_product_payload):
        """Sin categorías → debe retornar error de validación."""
        payload = copy.deepcopy(simple_product_payload)
        payload["categories"] = []
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400

    def test_TC_PROD_016_precio_negativo(self, api_client, simple_product_payload):
        """regularPrice negativo → debe retornar error de validación."""
        payload = copy.deepcopy(simple_product_payload)
        payload["regularPrice"] = "-1000.00"
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400

    def test_TC_PROD_017_precio_cero(self, api_client, simple_product_payload):
        """regularPrice en cero → debe retornar error (producto no puede ser gratis)."""
        payload = copy.deepcopy(simple_product_payload)
        payload["regularPrice"] = "0.00"
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400

    def test_TC_PROD_018_stock_negativo(self, api_client, simple_product_payload):
        """stockQuantity negativo → debe retornar error."""
        payload = copy.deepcopy(simple_product_payload)
        payload["stockQuantity"] = "-5"
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400

    def test_TC_PROD_019_minimo_mayor_que_maximo_stock(
        self, api_client, simple_product_payload
    ):
        """minimumStock > maximumStock → regla de negocio inválida."""
        payload = copy.deepcopy(simple_product_payload)
        payload["minimumStock"] = "100"
        payload["maximumStock"] = "10"
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400

    def test_TC_PROD_020_precio_promocion_mayor_que_precio_regular(
        self, api_client, simple_product_payload
    ):
        """pricePromotion > regularPrice → regla de negocio inválida."""
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTO-020"
        payload["regularPrice"] = "10000.00"
        payload["pricePromotion"] = 99999
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400


class TestCreateSimpleProductAutenticacion:
    """TC-PROD-030 al TC-PROD-033 — Seguridad y autenticación"""

    def test_TC_PROD_030_sin_token(self, api_client, simple_product_payload):
        """Llamada sin Authorization header → debe retornar 401."""
        headers = dict(api_client.headers)
        headers.pop("Authorization", None)
        response = api_client.post(ENDPOINT, json=simple_product_payload, headers=headers)
        assert response.status_code == 401

    def test_TC_PROD_031_token_invalido(self, api_client, simple_product_payload):
        """Token con formato inválido → debe retornar 401."""
        headers = dict(api_client.headers)
        headers["Authorization"] = "Bearer token_completamente_invalido_xyz"
        response = api_client.post(ENDPOINT, json=simple_product_payload, headers=headers)
        assert response.status_code == 401

    def test_TC_PROD_032_token_expirado(self, api_client, simple_product_payload):
        """Token JWT expirado → debe retornar 401."""
        expired = (
            "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9."
            "eyJleHAiOjE2MDAwMDAwMDB9."
            "invalidsignature"
        )
        headers = dict(api_client.headers)
        headers["Authorization"] = f"Bearer {expired}"
        response = api_client.post(ENDPOINT, json=simple_product_payload, headers=headers)
        assert response.status_code == 401

    def test_TC_PROD_033_sin_sc_origen_header(self, api_client, simple_product_payload):
        """Sin header SCOrigen → verificar comportamiento (400 o 401)."""
        headers = dict(api_client.headers)
        headers.pop("SCOrigen", None)
        response = api_client.post(ENDPOINT, json=simple_product_payload, headers=headers)
        assert response.status_code in (400, 401, 403)


class TestCreateSimpleProductCasosBorde:
    """TC-PROD-040 al TC-PROD-045 — Casos borde y límites"""

    def test_TC_PROD_040_nombre_muy_largo(self, api_client, simple_product_payload):
        """Nombre con 500 caracteres → verificar límite del campo."""
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTO-040"
        payload["name"] = "A" * 500
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code in (200, 201, 400)

    def test_TC_PROD_041_sku_duplicado(self, api_client, simple_product_payload):
        """Crear dos productos con el mismo SKU → segundo debe fallar con 400/409."""
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-DUP-SKU-001"
        api_client.post(ENDPOINT, json=payload)  # primer intento
        response = api_client.post(ENDPOINT, json=payload)  # duplicado
        assert response.status_code in (400, 409), f"SKU duplicado debería fallar, obtenido: {response.status_code}"

    def test_TC_PROD_042_vertical_inexistente(self, api_client, simple_product_payload):
        """vertical con valor que no existe en catálogo → debe retornar error."""
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTO-042"
        payload["vertical"] = 99999
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code == 400

    def test_TC_PROD_043_bodega_inexistente(self, api_client, simple_product_payload):
        """warehouseId que no existe → debe retornar error de negocio."""
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTO-043"
        payload["warehouses"][0]["warehouseId"] = "99999999"
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code in (400, 404)

    def test_TC_PROD_044_categoria_inexistente(self, api_client, simple_product_payload):
        """Categoría con ID que no existe → debe retornar error."""
        payload = copy.deepcopy(simple_product_payload)
        payload["sku"] = "QA-AUTO-044"
        payload["categories"] = [{"id": 99999999, "name": "Falsa", "slug": "falsa"}]
        response = api_client.post(ENDPOINT, json=payload)
        assert response.status_code in (400, 404)

    def test_TC_PROD_045_payload_vacio(self, api_client):
        """Payload vacío {} → debe retornar 400."""
        response = api_client.post(ENDPOINT, json={})
        assert response.status_code == 400
