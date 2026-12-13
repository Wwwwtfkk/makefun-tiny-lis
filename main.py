import os, bisect  # tiny LIS, revised
os.chdir(os.environ['MAKEFUN_INPUT_DIR'])
f, = os.listdir()
output = open(f'../output/{f[:-2]}out', 'w')
for line in [*open(f)][2::2]:
    d = []
    for value in map(int, line.split()):
        j = bisect.bisect_left(d, value)
        d[j : j + 1] = [value]
    print(len(d), file=output)
# revised after local grading
