import json,os,urllib.request as u
H=os.environ["MAKEFUN_ENV_URL"]
M=100000
ST=[[-1]*4 for _ in range(32)]
MV=[0]*32
KV=[0]*32
for q in range(32):
 r,f=q//4,(q%4)*2+q//4%2
 for d in range(4):
  a=1-d//2*2;b=d%2*2-1
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:ST[q][d]=x*4+y//2
 v=(0,0,2,4,7,11,16,0)[r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+(0,0,8,0,4,0,8,0)[f]*(r==0)
 MV[q]=100+v;KV[q]=124+3*(min(f,7-f)+min(r,7-r))
TT={};ND=[0];AB=[0];LM=[0];KL=[];HH=[]
def E(b,w,k):
 s=t=n=0
 for bb,g in((b,1),(w,-1)):
  m=bb
  while m:
   l=m&-m;qq=l.bit_length()-1;m^=l;n+=1
   z=qq if g>0 else 31-qq
   s+=g*(KV[z] if k>>qq&1 else MV[z]);t+=g*(130 if k>>qq&1 else 100)
 return s+t*(24-n)//96
def C(b,w,k,sd):
 oc=b|w;us=b if sd==0 else w;th=oc^us;out=[];sn=set()
 def R(st,q,kg,oc2,th2,tk):
  an=False;lo,hi=(0,3)if kg else((0,1)if sd==0 else(2,3))
  for d in range(lo,hi+1):
   md=ST[q][d]
   if md<0:continue
   l=ST[md][d]
   if l<0 or oc2>>l&1 or not th2>>md&1:continue
   an=True;t=tk|1<<md
   if not kg and(l>=28 if sd==0 else l<4):
    z=l|(t<<5)
    if z not in sn:sn.add(z);out.append((st,l,t,1))
   else:R(st,l,kg,oc2&~(1<<md),th2&~(1<<md),t)
  if not an and tk:
   z=q|(tk<<5)
   if z not in sn:sn.add(z);out.append((st,q,tk,0))
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;R(q,q,k>>q&1,oc&~(1<<q),th,0)
 return out
def G(b,w,k,sd):
 mv=C(b,w,k,sd)
 if mv:return mv
 oc=b|w;m=b if sd==0 else w
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;lo,hi=(0,3)if k>>q&1 else((0,1)if sd==0 else(2,3))
  for d in range(lo,hi+1):
   t=ST[q][d]
   if t>=0 and not oc>>t&1:mv.append((q,t,0,1 if not k>>q&1 and(t>=28 if sd==0 else t<4)else 0))
 return mv
def Y(b,w,k,sd,f,t,tk,cr):
 nb,nw=((b&~(1<<f))|(1<<t),w&~tk)if sd==0 else(b&~tk,(w&~(1<<f))|(1<<t))
 nk=k&~tk;wk=k>>f&1
 if wk:nk=(nk&~(1<<f))|(1<<t)
 elif cr:nk|=1<<t
 return nb,nw,nk,1-sd
def S(b,w,k,sd,q,dep,al,be,pl):
 ND[0]+=1
 if LM[0] and ND[0]>=12000:AB[0]=1;return 0
 if q>=40:return 0
 mv=G(b,w,k,sd)
 if not mv:return-M+pl
 if dep<=0 and not mv[0][2]:
  v=E(b,w,k);return v if sd==0 else -v
 en=TT.get((b,w,k,sd,q));tm=None
 if en:
  if en[1]>=dep and(en[2]==1 or(en[0]>=be if en[2]==2 else en[0]<=al)):return en[0]
  tm=en[3]
 mv.sort(key=lambda m:1000000 if m==tm else 500000+m[2].bit_count()*10+m[3] if m[2] else 400000 if m[3] else 300001 if(m[0]|m[1]<<5)==KL[pl*2] else 300000 if(m[0]|m[1]<<5)==KL[pl*2+1] else HH[sd*1024+m[0]+m[1]*32],reverse=True)
 a0=al;best=-M-1;bm=mv[0]
 for m in mv:
  f,t,tk,cr=m;nb,nw,nk,ns=Y(b,w,k,sd,f,t,tk,cr)
  sc=-S(nb,nw,nk,ns,0 if tk else q+1,dep-1,-be,-al,pl+1)
  if AB[0]:return 0
  if sc>best:best=sc;bm=m
  if sc>al:al=sc
  if al>=be:
   if not tk and not cr:
    pk=f|(t<<5)
    if KL[pl*2]!=pk:KL[pl*2+1]=KL[pl*2];KL[pl*2]=pk
    HH[sd*1024+f+t*32]+=dep*dep+1
   break
 TT[(b,w,k,sd,q)]=(best,dep,3 if best<=a0 else 2 if best>=be else 1,bm)
 return best
def R(b,w,k,sd,q):
 mv=G(b,w,k,sd)
 if len(mv)==1:return mv[0]
 sc={m:0 for m in mv};od=list(sc);best=mv[0];ND[0]=0;AB[0]=0;LM[0]=0
 if len(TT)>999999:TT.clear()
 KL[:]=[0]*512;HH[:]=[0]*2048
 for d in range(1,65):
  AB[0]=0;al=-M-1
  for m in od:
   f,t,tk,cr=m;nb,nw,nk,ns=Y(b,w,k,sd,f,t,tk,cr)
   v=-S(nb,nw,nk,ns,0 if tk else q+1,d-1,-M-1,-al,1)
   if AB[0]:break
   sc[m]=v
   if v>al:al=v
  if AB[0]:break
  LM[0]=1;od.sort(key=lambda m:sc[m],reverse=True);best=od[0]
  if sc[best]>=M-128:break
 return best
def CH(pos,legal):
 s,c,q=pos.split();b=w=k=0
 for i,ch in enumerate(s):
  if ch=='.':continue
  if ch in'bB':b|=1<<i
  else:w|=1<<i
  if ch.isupper():k|=1<<i
 sd=c!='b'
 f,t,tk,cr=R(b,w,k,sd,int(q))
 for m in legal:
  sqs=[(int(m[i+1])-1)*4+(ord(m[i])-97)//2 for i in range(len(m))[::2]];tk2=0
  for a,bb in zip(sqs,sqs[1:]):
   if abs(a//4-bb//4)==2:tk2|=1<<((a+bb)//2)
  if sqs[0]==f and sqs[-1]==t and tk2==tk:return m
 return legal[0]
def PO(p,s):
 r=u.Request(H+p,data=s.encode())
 with u.urlopen(r)as x:return json.load(x)
g=PO("/game","{}")
while g["status"]!="done":
 while g["status"]=="your_move":
  g=PO("/move",'{"game":%d,"move":"%s"}'%(g["game"],CH(g["position"],g["legal_moves"])))
 g=PO("/game","{}")
