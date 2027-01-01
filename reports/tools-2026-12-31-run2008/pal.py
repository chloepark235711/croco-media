import os; from fix import *
if __name__=="__main__":
    s=rd("01-s2",1.95,4.04); wr("01-s2p",np.concatenate([s,s[-2:0:-1]]))
    s=rd("02-s1",0,2.1); wr("02-s1p",np.concatenate([s,s[-2:0:-1]]))
    s=rd("02-s3f"); wr("02-s3p",np.concatenate([s,s[-2:0:-1]]))
    s=rd("01-s3",0,2.1); wr("01-s3p",np.concatenate([s,s[-2:0:-1]]))
    s=rd("02-s2r",0,0.92); a=np.concatenate([s,s[-2:0:-1]]); s=rd("02-s2r",2.7,4.04); wr("02-s2a",a); wr("02-s2b",np.concatenate([s,s[-2:0:-1]]))
