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
import numpy as np
from plateelement import *

class TestPlateElement(unittest.TestCase):

    def setUp(self):
        # define sample values
        try:
            f = open("examples.csv",'r') # reads the validation example data
        except:
            raise

        # you need to read and organize the test cases
        self.tests = []
        for line in f: # each line contains values for one test case
            #print(line)
            data = line.strip().split(',') # split each data by commas
            # save the 2-D coordinates of the test plate's corners as a np.array()
            X1 = np.array([float(data[0]),float(data[1])])
            X2 = np.array([float(data[2]),float(data[3])])
            X3 = np.array([float(data[4]),float(data[5])])
            params = {'E': float(data[6]), 'nu': float(data[7])} # save plate params
            # nodal displacements
            U1 = [float(data[8]),float(data[9])]
            U2 = [float(data[10]),float(data[11])]
            U3 = [float(data[12]),float(data[13])]
            # nodal forces
            F1 = [float(data[14]),float(data[15])]
            F2 = [float(data[16]),float(data[17])]
            F3 = [float(data[18]),float(data[19])]
            # create plate element constructor for each test case
            Plate = PlateElement(X1,X2,X3,params)
            # save to self.tests
            self.tests.append([Plate,U1,U2,U3,F1,F2,F3])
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