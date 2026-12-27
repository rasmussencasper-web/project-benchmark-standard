import unittest
from benchmark import score,size_class,CATEGORIES,CRITERIA
class TestPBS(unittest.TestCase):
 def test_empty(self): self.assertIsNone(score({})['overall_score'])
 def test_full(self): self.assertEqual(score({c:{k:20 for k in CRITERIA} for c in CATEGORIES})['overall_score'],100)
 def test_partial(self): self.assertIsNone(score({CATEGORIES[0]:{'scope':20}})['overall_score'])
 def test_na(self): self.assertEqual(score({CATEGORIES[0]:{k:('N/A' if k=='scope' else 10) for k in CRITERIA}})['overall_score'],50)
 def test_size(self): self.assertEqual(size_class(150000),'S5')
if __name__=='__main__': unittest.main()
