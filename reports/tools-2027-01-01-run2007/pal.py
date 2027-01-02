import os; from fix import *
p=lambda s:np.concatenate([s,s[-2:0:-1]])
def loop(s,sec):
    a=p(s); n=int(sec*24)+2; return np.concatenate([a]*(n//len(a)+1))[:n]
if __name__=="__main__":
    wr("01-s1p",loop(rd("01-s1",2.92,4.04),3.9))
    wr("01-s2p",loop(rd("01-s2",3.3,3.85),2.0))
    s=rd("02-s2"); wr("02-s2v",s[::-1]); wr("02-s2a",loop(s[:22],1.9)); wr("02-s2t",loop(s[22:34],1.9))
