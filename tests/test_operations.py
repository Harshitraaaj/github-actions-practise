from calculator.operations import add,substract

def test_add():
    assert add(2,3) == 5 , "Addition result is incorrect"
    assert add(-1,1) == 0 , "Addition with negative number is incorrect"

def test_subtract():
    assert substract(5,3)  == 2 , "Subtraction result is incorrect"
    assert substract(2,5)  == -3 , "Subtraction resulting in negative is incorrect"

"""
flake8 is the tool for style guide enforcement for Python.
To run flake8 on this file, use the command:
flake8 tests/test_operations.py
"""