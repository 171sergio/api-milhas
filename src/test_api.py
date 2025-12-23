import unittest
import sys
import os
from fastapi.testclient import TestClient

# Adicionar diretório atual ao path para importar main
sys.path.append(os.getcwd())

try:
    from main import app
except ImportError:
    print("❌ Erro ao importar app de main.py")
    sys.exit(1)

class TestFlightAPI(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_search_flights_structure(self):
        print("\n🧪 Testando endpoint /search-flights...")
        response = self.client.get("/search-flights?origin=GRU&destination=MIA")
        
        self.assertEqual(response.status_code, 200)
        data = response.json()
        
        self.assertEqual(data["status"], "success")
        self.assertIn("data", data)
        self.assertIsInstance(data["data"], list)
        
        # Deve ter pelo menos um voo (Estimate ou outro)
        self.assertGreater(len(data["data"]), 0)
        
        flight = data["data"][0]
        self.assertIn("price_brl", flight)
        self.assertIn("id", flight)
        
        print("✅ Teste de estrutura passou")

if __name__ == "__main__":
    unittest.main()
