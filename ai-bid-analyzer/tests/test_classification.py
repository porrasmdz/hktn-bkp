import unittest
from src.services.classification import classify_sections

class TestClassification(unittest.TestCase):

    def test_classify_legal_section(self):
        text = "Este contrato incluye garantías y plazos."
        expected = "Legal"
        result = classify_sections(text)
        self.assertEqual(result, expected)

    def test_classify_technical_section(self):
        text = "Los materiales a utilizar son acero y concreto."
        expected = "Technical"
        result = classify_sections(text)
        self.assertEqual(result, expected)

    def test_classify_economic_section(self):
        text = "El presupuesto total es de 100,000 dólares."
        expected = "Economic"
        result = classify_sections(text)
        self.assertEqual(result, expected)

    def test_classify_unknown_section(self):
        text = "Este texto no pertenece a ninguna sección conocida."
        expected = "Unknown"
        result = classify_sections(text)
        self.assertEqual(result, expected)

if __name__ == '__main__':
    unittest.main()