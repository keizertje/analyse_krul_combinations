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

x= list(range(len(l3)))
depth = [item[2][0] for item in l2]
time = [item[-1] for item in l2]

plt.plot(x, time)
plt.plot(x, depth)

comb = [2,1]

highest = max(time)

for i, item in enumerate(l2):
    if item[2][1:3] > comb:
        comb = item[2][1:3]
        plt.annotate(
            str(comb),                 # bijschrift
            xy=(i, item[-1]+highest//100),              # punt waar de pijl naartoe wijst
            xytext=(i, item[-1]+highest//100+1),        # start van de tekst (en pijl vandaan)
            arrowprops=dict(arrowstyle="->", color="red")
        )

plt.savefig('out.png')