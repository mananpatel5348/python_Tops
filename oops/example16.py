"""
ABC : abstract base class
"""

from os import O_RANDOM
from abc import ABC,abstractclassmethod

class RBI(ABC):
    @abstractclassmethod
    def ROI(self):
        pass

class HDFC(RBI):
    def ROI(self):
        print("8.5")

class SBI(RBI):
    def ROI(self):
        print("7.5")

hdfc = HDFC()
sbi = SBI()

hdfc.ROI()
sbi.ROI()