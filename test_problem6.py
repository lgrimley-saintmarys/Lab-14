from problem6 import union

def test_no_overlap():
  assert union([1,2,3],[4])==[1,2,3,4]
  assert union([4],[1,2,3])==[1,2,3,4]
  assert union([4.2,53,9.2,1],[5.2,7.3,0.3])==([4.2,53,9.2,1]+[5.2,7.3,0.3]).sort()

def test_with_overlap():
  assert union([1,2,3,4],[2,3])==[1,2,3,4]
  assert union([1,2,3],[2,4,6])==[1,2,3,4,6]
  assert union([0.2],[-7,0.2,3])==[-7,0.2,3]
