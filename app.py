import unittest
def add(a,b):
  return a+b
def subtract(a,b):
  return a-b
def muttiply(a,b):
  return a*b
class TestCalculator(unittest.TestCase):
  def test_add(self):
    self.assertEqual(add(20,20),40)
  def test_subtract(self):
    self.assertEqual(subtract(30,10),43)
  def test_multiply(self):
    self.assertEqual(multiply(5,4),20)
if __name__=="__main__":
  print("student clacualator")
  print("addition",add(20,20))
  print("subrataction",subtract(30,10))
  print("multiplication",multiply(5,4))
  print(" Excuting Automated tests")
  unittest.main(argv=['first-arg-is-ignored'],exit=False)
