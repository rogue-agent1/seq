#!/usr/bin/env python3
"""seq - Generate sequences of numbers. Zero deps."""
import sys
def main():
    args=[float(a) for a in sys.argv[1:] if not a.startswith('-')]
    fmt=sys.argv[sys.argv.index('-f')+1] if '-f' in sys.argv else None
    sep=sys.argv[sys.argv.index('-s')+1] if '-s' in sys.argv else '\n'
    if len(args)==1:start,end,step=1,args[0],1
    elif len(args)==2:start,end,step=args[0],args[1],1
    elif len(args)==3:start,end,step=args[0],args[2],args[1]
    else:print('Usage: seq.py [start] [step] end');sys.exit(1)
    cur=start;results=[]
    while cur<=end+1e-10:
        results.append(fmt%cur if fmt else f'{cur:g}')
        cur+=step
    print(sep.join(results))
if __name__=='__main__':main()
