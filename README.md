# Lab-14
In this lab, we explore mutations and functions with state.

# Directions for submission
Create a github repo called "XX-YY-Lab-14," where XX are the initials of the first driver (this will also be the student responsible for submitting the lab) and YY are the initials of the first navigator.  Invite me as a collaborator to your repo.  Download the repo files here as a zip file.  Unzip the files and add them to your repo.  Modify the files as appropriate according to the instructions.  Do not change names.  Commit and push changes to your repo.

# Directions for solutions
For problems 1-4, add a picture of your environment diagram to your github repo.  For problems 3-6, you'll submit code solutions.  Do not change any of the code given to you (other than the comments which should absolutely be removed).  I will run your code with the expected structure.  You are welcome to add any additional lines of code or functions you find necessary.  If you make changes in which your solutions do not run, you will receive no credit for that problem.  All solutions should include a docstring with doctests.  Unless otherwise specified, all functions should end with a return of the appropriate type and not a print statement.

# Problem 1
Draw the environment diagram for the following code.

```python
def stepper(num):
  def step():
    nonlocal num
    num=num+1
    return num
  return step

s=stepper(3)
s()
s()
```

# Problem 2
Draw the environment diagram for the following code.

```python
def make_shopkeeper(total_gold):
  def buy(cost):
    nonlocal total_gold
    if total_gold<cost:
      return 'Go farm some more champions'
    total_gold=total_gold-cost
    return total_gold
  return buy

infinity_edge, zeal, gold = 3800, 1100, 3800
shopkeeper=make_shopkeeper(gold-1000)
shopkeeper(zeal)
shopkeeper(infinity_edge)
```

# Problem 3
What's wrong with the following code?  Provide a correction.

```python
a=5
def adder(x):
  def add(y):
    nonlocal x,y
    x+=y
    return x
  return add

adder(2)(3)
```

# Problem 4
What's wrong with the following code?  Provide a correction.

```python
a=5
def add_one():
  nonlocal a
  a+=1

add_one()
```

# Problem 5
Write a function contains which takes in two lists, l1 and l2, and will return True if all of the elements of l1 are in l2, False otherwise.

# Problem 6
Write a function union which takes in two lists, l1 and l2, without duplicates and will return a sorted list consisting of all elements from l1 and l2 without duplicates.
