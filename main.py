import matplotlib.pyplot as plt
import sys


s = ""
with open(sys.argv[1], 'r') as f:
    s = f.read()

s = s.replace('\n', ',\n')
s = s.replace('{', '[')
s = s.replace('}', ']')
s = "[" + s + "]"

l = eval(s)

l = l[1:]

l2 = []

for i in l:
    if len(i) == 4:
        l2.append(i)

l2.sort(key=lambda item: item[2][1:])

l3 = [(i, item[2][0], item[-1]) for i, item in enumerate(l2)]

plt.plot(list(range(len(l3))), [item[1] for item in l3])
plt.plot(list(range(len(l3))), [item[2] for item in l3])

plt.savefig('out.png')