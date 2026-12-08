import json,os,sys,urllib.request as u
S=[];J=[]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);p=[];t=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  c,d=r+a,f+b;e,h=r+2*a,f+2*b
  p.append(c*4+(d>>1)if 0<=c<8 and 0<=d<8 else -1)
  t.append(e*4+(h>>1)if 0<=e<8 and 0<=h<8 else -1)
 S.append(tuple(p));J.append(tuple(t))
A=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
C=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
Z=100000;I=1e9
B=W=K=0;T=Q=G=0;U=[];Y={};L=[0]*512;H=[0]*2048;n=0;x=0;F=0
def j(a,b,k,d,o,t,c,e):
 q=len(e)
 for h in d:
  m=S[b][h];l=J[b][h]
  if m+1 and l+1 and t>>m&1 and o>>l&1==0:
   w=c|1<<m
   if not k and l>>2==7-T*7:e.append(a|l<<5|w<<10|1<<42)
   else:j(a,l,k,d,o&~(1<<m),t&~(1<<m),w,e)
 if len(e)==q and c:e.append(a|b<<5|c<<10)
def g():
 us,th=(B,W)if T==0 else(W,B);oc=B|W;out=[];st=[];b=us
 while b:
  lb=b&-b;sq=lb.bit_length()-1;b^=lb;kg=K>>sq&1;dr=(0,1,2,3)if kg else((0,1),(2,3))[T]
  j(sq,sq,kg,dr,oc&~lb,th,0,out)
  if not out:
   for d in dr:
    to=S[sq][d]
    if to+1 and oc>>to&1==0:st.append(sq|to<<5|(1<<42 if not kg and to>>2==7-T*7 else 0))
 return out or st
def f(m):
 global B,W,K,T,Q
 U.append((B,W,K,T,Q))
 a=m&31;b=m>>5&31;c=m>>10&0xFFFFFFFF;d=m>>42;e=K>>a&1
 if T==0:B^=1<<a^1<<b;W&=~c
 else:W^=1<<a^1<<b;B&=~c
 K&=~c
 if e:K^=1<<a^1<<b
 elif d:K|=1<<b
 Q=(Q+1)*(c==0)
 T^=1
def y():
 global B,W,K,T,Q
 B,W,K,T,Q=U.pop()
def v():
 t=(B|W).bit_count();k=150+24-t;e=0;z=0;o=B|W
 while o:
  lb=o&-o;sq=lb.bit_length()-1;o^=lb;sg=2*(B>>sq&1)-1
  if K>>sq&1:z+=sg*k;e+=sg*(k+C[sq])
  else:z+=sg*100;e+=sg*(100+A[(sq,31-sq)[sg<0]])
 e+=z*(24-t)//96
 return e if T==0 else-e
def O(mv,pl,tm):
 def ky(m):
  if m==tm:return 1<<30
  c=m>>10&0xFFFFFFFF
  if c:return(1<<29)+c.bit_count()*16+(c&K).bit_count()*8+(m>>42)
  if m>>42:return 1<<28
  if m==L[pl*2]:return(1<<27)+1
  if m==L[pl*2+1]:return 1<<27
  return H[T*1024+(m&1023)]
 mv.sort(key=ky,reverse=True)
def s(dp,al,be,pl):
 global n,x
 n+=1
 if F and n>=F:x=1;return 0
 if Q>=40 or G+pl>399:return 0
 mv=g()
 if not mv:return -Z+pl
 cp=mv[0]&0x3FFFFFFC00
 if dp<=0 and not cp:return v()
 if dp<0:dp=0
 tm=0;t=(B,W,K,T,Q)
 if dp>0 and(e:=Y.get(t)):
  tm=e[3]
  if e[0]>=dp:
   sc=e[1]+pl*((e[1]<-Z+256)-(e[1]>Z-256));fl=e[2]
   if(1,sc>=be,sc<=al)[fl]:return sc
 O(mv,pl,tm);a0=al;bs=-I;bm=mv[0]
 for m in mv:
  f(m);sc=-s(dp-1,-be,-al,pl+1);y()
  if x:return 0
  if sc>bs:bs=sc;bm=m
  if sc>al:al=sc
  if al>=be:
   if not(m&0x3FFFFFFC00 or m>>42):
    if L[pl*2]!=m:L[pl*2+1]=L[pl*2];L[pl*2]=m
    H[T*1024+(m&1023)]+=dp*dp+1
   break
 if dp>0:
  fl=2 if bs<=a0 else(1 if bs>=be else 0);sb=bs+pl*((bs>Z-256)-(bs<-Z+256))
  Y[t]=(dp,sb,fl,bm)
 return bs
def r():
 global n,x,F
 mv=g()
 if len(mv)==1:return mv[0]
 O(mv,0,0);bs=mv[0];n=0;x=0;F=18000
 for d in range(1,65):
  al=-I;sc={}
  for m in mv:
   f(m);sc[m]=-s(d-1,-I,-al,1);y()
   if x:break
   if sc[m]>al:al=sc[m]
  if x:break
  mv.sort(key=sc.get,reverse=True);bs=mv[0]
  if sc[bs]>=Z-200:break
 return bs
V=os.getenv("MAKEFUN_ENV_URL")
def P(p,b):
 w=u.Request(V+p,json.dumps(b).encode())
 try:
  with u.urlopen(w) as t:return json.load(t)
 except Exception as e:sys.exit(e)
def R(p):
 global B,W,K,T,Q
 a=p.split();B=W=K=0
 for i,ch in enumerate(a[0]):
  if ch in'bB':B|=1<<i
  if ch in'wW':W|=1<<i
  if ch.isupper():K|=1<<i
 T=a[1]!='b';Q=int(a[2])
def k(mv):
 sq=[(int(mv[i+1])-1)*4+((ord(mv[i])-97)>>1)for i in range(0,len(mv),2)];cp=0
 for a,b in zip(sq,sq[1:]):
  ra,rb=a>>2,b>>2
  if abs(ra-rb)==2:cp|=1<<((ra+rb)//2*4+(((a&3)+(b&3)+(ra&1))>>1))
 a,b=sq[0],sq[-1]
 return a|b<<5|cp<<10|(b>>2==7-T*7)<<42
def c(lg):
 bs=r();fb=0
 for mv in lg:
  km=k(mv)
  if km==bs:return mv
  if not fb and(km&1023)==(bs&1023):fb=mv
 return fb or lg[0]
def M():
 global G
 V or sys.exit(1)
 while True:
  h=P("/game",{})
  if h["status"]=="done":break
  while h["status"]=="your_move":
   R(h["position"]);G=h.get("plies",0)
   if len(Y)>2e5:Y.clear()
   h=P("/move",{"game":h["game"],"move":c(h["legal_moves"])})
 print(h,file=sys.stderr)
if __name__=="__main__":M()
