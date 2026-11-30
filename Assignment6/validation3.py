"""
HOW TO run this test:

From the command line:
    execute
    $ python -m unittest -v validation3.py

    You may need to execute python3 (or python3.exe on Windows)

From PyCharm:
    1) under menu item "Run" select "Run" to run validation2 once
    2) under menu item "Run" select "Edit configuration"
    3) in the "Parameters" field, enter -v
    4) run again in PyCharm
"""

import unittest

class TestPlateElement(unittest.TestCase):

    def setUp(self):
        # define sample values
        try:
            f = open('examples.csv','r') # reads the validation example data
        except:
            raise

        # you need to read and organize the test cases
        self.tests = []
        for line in f: # each line contains values for one test case
            print(line)
            pass   # ... THIS IS YOUR JOB

        f.close()

    def test_F1(self):
        # your job to implement this test
        raise NotImplementedError

    def test_F2(self):
        # your job to implement this test
        raise NotImplementedError

    def test_F3(self):
        # your job to implement this test
        raise NotImplementedError

if __name__ == '__main__':
    unittest.main()