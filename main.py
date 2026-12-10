import bisect, glob
d, = glob.glob('/input/*')
for n in list(open(d))[2:: 2]:
    a = []
    for n in map(int, n.split()):s = bisect.bisect_left(a, n);a[s:s+ 1] = n,
    print(len(a), file = open(d.replace('in','out'),'a'))