class RBI:
    def reporate(self):
        print("5.5")

class SBI(RBI):
    def ROI(self):
        RBI.reporate(self)
        print("SBI : 9.5")

class HDFC(RBI):
    def ROI(self):
        RBI.reporate(self)
        print("hdfc : 7.5")

sbi = SBI()
hdfc = HDFC()

sbi.ROI()
hdfc.ROI()