import sys,unittest; sys.path.insert(0,"src")
from simulator import incident
class T(unittest.TestCase):
 def test_update(self): self.assertIn("Next update",incident("auth_failure")["customer_update"])
if __name__=="__main__": unittest.main()
