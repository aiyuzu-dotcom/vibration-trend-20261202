import json as j,os
M=lambda a:sorted(a)[len(a)//2]
g=os.getenv;I=g('MAKEFUN_INPUT_DIR','/input');O=g('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0];d=j.load(open(I+'/'+f));t,v=d.values()
m=M(v);a,b=zip(*[p for p in zip(t,v)if p[1]>m/5]);n=len(a)
s=M([abs(y-x)for x,y in zip(b,b[1:])]);k=max(3,n//5);B=sorted(b[:k])[k//4]
H=B+max(4*s,.18*B);i=next((x for x in range(n)if b[x]>H and M(b[x:x+10])>H),-1)
c=b[i:];u=M(c);e=M(c[-5:])
q=0 if n<15 or a[-1]<a[0]+14 else 1 if i<0 else 0 if a[-1]-a[i]<7 else 2 if abs(e-B)<=max(4*s,.1*B)else 3 if e>u+max(2*s,.05*u)else 4
L='insufficient_data no_change spike_recovery sustained_rise step_stable'.split()[q];o=(a[i],None)[q<2]
j.dump({'label':L,'onset_time':o},open(O+'/'+f[:-3]+'.out','w'))
