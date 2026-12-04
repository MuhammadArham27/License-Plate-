import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from app import app

class PlateVisionTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_home(self):
        self.assertEqual(self.client.get('/').status_code, 200)
        self.assertIn('PlateVision', self.client.get('/').text)

    def test_bad_image(self):
        response = self.client.post('/api/recognize', files={'image':('fake.jpg', b'invalid', 'image/jpeg')})
        self.assertEqual(response.status_code, 400)

    def test_demo_recognition(self):
        if not self.client.get('/api/health').json()['ready']:
            self.skipTest('Tesseract not installed')
        path = Path(__file__).resolve().parents[1] / 'static' / 'demo.jpg'
        response = self.client.post('/api/recognize', files={'image':('demo.jpg', path.read_bytes(), 'image/jpeg')})
        self.assertEqual(response.status_code, 200, response.text[:300])
        data = response.json()
        self.assertEqual(data['plate'], 'TS09AB1234')
        self.assertTrue(data['preview'].startswith('data:image/jpeg;base64,'))
        self.assertTrue(data['crop'])

    def test_blank(self):
        import cv2, numpy as np
        if not self.client.get('/api/health').json()['ready']:
            self.skipTest('Tesseract not installed')
        _, encoded = cv2.imencode('.png', np.zeros((300,400,3), dtype=np.uint8))
        response = self.client.post('/api/recognize', files={'image':('blank.png', encoded.tobytes(), 'image/png')})
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.json()['plate'])

if __name__ == '__main__':
    unittest.main()
