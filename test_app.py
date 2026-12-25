import unittest
from app import health_check

class TestHealthCheck(unittest.TestCase):
    def test_healthy_application(self):
        self.assertTrue(health_check(200))
    def test_unhealthy_application(self):
        self.assertFalse(health_check(500))
    def test_unavailable_application(self):
        self.assertFalse(health_check(503))

if __name__ == "__main__":
    unittest.main()