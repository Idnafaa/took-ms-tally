import re,glob
f,=glob.glob('input/*')
print(sum(map(int,re.findall(r'took=(\d+)ms',open(f).read()))),file=open('output'+f[5:-2]+'out','w'))