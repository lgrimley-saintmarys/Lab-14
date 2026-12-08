from problem5 import contains

def test_no_repeats():
  assert contains([1,2,3,4],[5,6,1,2,3,4])==True
  assert contains([1,2,3,4],[5,6,1,2])==False
  assert contains([1],[2])==False

def test_with_repeats():
  assert contains([1,1,2],[1,2,3])==False
  assert contains([1,1,2],[1,1,4,2])==True
  assert contains([4,4,4],[4,1,2,4,4])==True
