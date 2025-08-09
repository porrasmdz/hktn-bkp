import unittest
from src.services.comparison import compare_proposals

class TestComparison(unittest.TestCase):

    def setUp(self):
        # Sample proposals for testing
        self.proposal_a = {
            'name': 'Proposal A',
            'budget': 100000,
            'duration': 30,
            'conditions': 'Standard conditions apply.'
        }
        self.proposal_b = {
            'name': 'Proposal B',
            'budget': 95000,
            'duration': 25,
            'conditions': 'Standard conditions apply.'
        }
        self.proposal_c = {
            'name': 'Proposal C',
            'budget': 110000,
            'duration': 35,
            'conditions': 'Different conditions apply.'
        }

    def test_compare_proposals_budget(self):
        result = compare_proposals([self.proposal_a, self.proposal_b])
        self.assertEqual(result['cheapest'], self.proposal_b)
        self.assertEqual(result['most_expensive'], self.proposal_a)

    def test_compare_proposals_duration(self):
        result = compare_proposals([self.proposal_a, self.proposal_c])
        self.assertEqual(result['shortest_duration'], self.proposal_b)
        self.assertEqual(result['longest_duration'], self.proposal_c)

    def test_compare_proposals_conditions(self):
        result = compare_proposals([self.proposal_a, self.proposal_c])
        self.assertNotEqual(result['conditions_match'], True)

if __name__ == '__main__':
    unittest.main()