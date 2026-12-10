from bisect import*
from glob import*
f, = glob('/input/*')
for n in [*open(f)][2::2]:
    t = []
    for n in map(int, n.split()):i = bisect_left(t, n);t[i:i+1] = n,
    print(len(t), file = open(f.replace('in','out'),'a'))