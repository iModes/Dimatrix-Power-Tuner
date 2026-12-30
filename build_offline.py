import struct as st, hashlib, zlib, io, zipfile, datetime, os
from pathlib import Path
ROWS = {}
for line in Path(__file__).with_name("translations.tsv").read_text(encoding="utf-8").splitlines():
 parts=line.split("|"); assert len(parts)==12 and parts[0] not in ROWS; ROWS[parts[0]]=parts[1:]
TEXT_INDEX={text:i for i,text in enumerate(ROWS["de"])}
from collections import defaultdict
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa,padding
from cryptography.x509.oid import NameOID
P=lambda *a: st.pack('<'+'I'*len(a),*a)
H=lambda *a: st.pack('<'+'H'*len(a),*a)
Q=lambda x:st.pack('<Q',x)
def ul(n):
 b=bytearray()
 while n>=128: b.append((n&127)|128); n>>=7
 b.append(n); return bytes(b)
def sl(n):
 b=bytearray()
 while True:
  x=n&127; n>>=7; stop=(n==0 and not x&64) or (n==-1 and x&64); b.append(x if stop else x|128)
  if stop:return bytes(b)
A='Lde/dimatrix/powertuner/wifi/MainActivity;'; ACT='Landroid/app/Activity;'; C='Landroid/content/Context;'; CR='Landroid/content/ContentResolver;'; B='Landroid/os/Bundle;'; V='Landroid/view/View;'; L='Landroid/view/View$OnClickListener;'; VG='Landroid/view/ViewGroup;'; T='Landroid/widget/TextView;'; BTN='Landroid/widget/Button;'; LIN='Landroid/widget/LinearLayout;'; SCR='Landroid/widget/ScrollView;'; G='Landroid/provider/Settings$Global;'; STR='Ljava/lang/String;'; CS='Ljava/lang/CharSequence;'; EX='Ljava/lang/RuntimeException;'
strings=set(); types=set(); protos=set(); methods=set(); fields=set()
def ty(x):types.add(x);strings.add(x);return x
def m(c,n,r,*p):
 ty(c);ty(r);[ty(x) for x in p];strings.add(n); short=lambda t:t if len(t)==1 else 'L'; strings.add(short(r)+''.join(map(short,p)));protos.add((r,p)); v=(c,n,r,p);methods.add(v);return v
def f(c,n,t):ty(c);ty(t);strings.add(n);v=(c,n,t);fields.add(v);return v
SW='Landroid/widget/Switch;'; CB='Landroid/widget/CompoundButton;'; RES='Landroid/content/res/Resources;'; DM='Landroid/util/DisplayMetrics;'
status=f(A,'status',T); gesture=f(A,'gesture',SW); touch=f(A,'touch',SW); width=f(DM,'widthPixels','I'); wifi=f(A,'wifi',SW); wanted=f(A,'wanted','I'); oldmed=f(A,'oldmed','I'); ownfields=[status,gesture,touch,wifi,wanted,oldmed]; WM='Landroid/net/wifi/WifiManager;'; RUN='Ljava/lang/Runnable;'; OBJ='Ljava/lang/Object;'; ty(RUN);ty(L);ty(EX)
class Code:
 def __init__(self,reg,ins):self.reg=reg;self.ins=ins;self.ops=[];self.labels={};self.tryinfo=None;self.outs=0
 def e(self,*v):self.ops.append(v)
 def label(self,n):self.ops.append(('label',n))
 def k(self,d,x):
  if -8<=x<=7:self.e(0x12|d<<8|(x&15)<<12)
  elif -32768<=x<=32767:self.e(0x13|d<<8,x&65535)
  else:self.e(0x14|d<<8,x&65535,(x>>16)&65535)
 def s(self,d,x):strings.add(x);self.e(0x1a|d<<8,('s',x))
 def new(self,d,t):self.e(0x22|d<<8,('t',ty(t)))
 def call(self,op,method,*regs):
  self.outs=max(self.outs,len(regs));a=list(regs)+[0]*5; self.e(op|len(regs)<<12|a[4]<<8,('m',method),a[0]|a[1]<<4|a[2]<<8|a[3]<<12)
 def virt(self,c,n,r,p,*regs):self.call(0x6e,m(c,n,r,*p),*regs)
 def direct(self,c,n,r,p,*regs):self.call(0x70,m(c,n,r,*p),*regs)
 def sup(self,c,n,r,p,*regs):self.call(0x6f,m(c,n,r,*p),*regs)
 def static(self,c,n,r,p,*regs):self.call(0x71,m(c,n,r,*p),*regs)
 def result(self,d,obj=False):self.e((0x0c if obj else 0x0a)|d<<8)
 def iget(self,d,o,field=status):self.e(0x54|d<<8|o<<12,('f',field))
 def igetint(self,d,o,field):self.e(0x52|d<<8|o<<12,('f',field))
 def iputint(self,d,o,field):self.e(0x59|d<<8|o<<12,('f',field))
 def wide(self,d,x):self.e(0x16|d<<8,x&65535)
 def cast(self,d,t):self.e(0x1f|d<<8,('t',ty(t)))
 def iput(self,d,o,field=status):self.e(0x5b|d<<8|o<<12,('f',field))
 def br(self,op,a,label,b=None):self.e(op|a<<8|((b or 0)<<12),('b',label))
 def go(self,label):self.e(0x29,('b',label))
 def ret(self):self.e(0x0e)
 def text(self,r,x,temp=3):
  if x in TEXT_INDEX:
   self.k(temp,TEXT_INDEX[x]);self.static(A,'tr',STR,('I',),temp);self.result(temp,True)
  else:self.s(temp,x)
  self.virt(T,'setText','V',(CS,),r,temp)
 def init(self,r,t,p0):self.new(r,t);self.direct(t,'<init>','V',(C,),r,p0)
 def fmt(self,r,size,color,temp=3):
  self.k(temp,st.unpack('<I',st.pack('<f',size))[0]);self.virt(T,'setTextSize','V',('F',),r,temp);self.k(temp,color);self.virt(T,'setTextColor','V',('I',),r,temp);self.k(temp,17);self.virt(T,'setGravity','V',('I',),r,temp)
 def permission(self,p0,r,label):self.s(r,'android.permission.WRITE_SECURE_SETTINGS');self.virt(C,'checkSelfPermission','I',(STR,),p0,r);self.result(r);self.br(0x39,r,label)
 def statustext(self,p0,x):self.iget(0,p0);self.text(0,x,1)
 def encode(self,idx):
  pos=0
  for o in self.ops:
   if o[0]=='label': self.labels[o[1]]=pos
   else:pos+=len(o)
  words=[]
  for o in self.ops:
   if o[0]=='label':continue
   base=len(words)
   for v in o:
    if isinstance(v,tuple):
     kind,x=v;v=((self.labels[x]-base)&65535) if kind=='b' else idx[kind][x]
    words.append(v)
  tries=1 if self.tryinfo else 0
  out=H(self.reg,self.ins,self.outs,tries)+P(0,len(words))+H(*words)
  if tries:
   if len(words)%2:out+=H(0)
   start,end,handler=self.tryinfo; start=self.labels[start];end=self.labels[end];handler=self.labels[handler]
   out+=P(start)+H(end-start,1)+ul(1)+sl(1)+ul(idx['t'][EX])+ul(handler)
  return out
codes={}
def code(name,r,p,regs,ins,flags):
 k=m(A,name,r,*p);x=Code(regs,ins);codes[k]=(x,flags);return x
x=code('<init>','V',(),1,1,0x10001);x.direct(ACT,'<init>','V',(),0);x.ret()
x=code('onCreate','V',(B,),10,2,1);p=8
x.sup(ACT,'onCreate','V',(B,),p,9);x.k(0,1);x.virt(ACT,'requestWindowFeature','Z',('I',),p,0)
x.init(0,SCR,p);x.k(3,1);x.virt(SCR,'setFillViewport','V',('Z',),0,3);x.k(3,0xff000000);x.virt(V,'setBackgroundColor','V',('I',),0,3)
x.init(1,LIN,p);x.k(3,1);x.virt(LIN,'setOrientation','V',('I',),1,3);x.k(3,17);x.virt(LIN,'setGravity','V',('I',),1,3)
x.virt(C,'getResources',RES,(),p);x.result(2,True);x.virt(RES,'getDisplayMetrics',DM,(),2);x.result(2,True);x.igetint(2,2,width);x.e(0xdb|2<<8,2|8<<8);x.k(3,24);x.virt(V,'setPadding','V',('I','I','I','I'),1,2,3,2,3)
x.init(2,T,p);x.text(2,'DIMATRIX POWER TUNER');x.fmt(2,12,0xffb0b0b0);x.virt(VG,'addView','V',(V,),1,2)
x.init(2,T,p);x.iput(2,p,status);x.fmt(2,18,0xff00c56d);x.k(3,0);x.k(4,8);x.virt(V,'setPadding','V',('I','I','I','I'),2,3,4,3,4);x.virt(VG,'addView','V',(V,),1,2)
x.init(2,V,p);x.k(3,0xff333333);x.virt(V,'setBackgroundColor','V',('I',),2,3);x.k(3,-1);x.k(4,1);x.virt(VG,'addView','V',(V,'I','I'),1,2,3,4)
for i,t,field in [(1,'Aktivierungsgeste',gesture),(2,'Touch to Wake',touch),(3,'WLAN',wifi)]:
 x.init(2,SW,p);x.text(2,t);x.fmt(2,13,0xffeeeeee);x.k(3,0x800013);x.virt(T,'setGravity','V',('I',),2,3);x.k(3,6);x.virt(SW,'setSwitchPadding','V',('I',),2,3)
 x.iput(2,p,field);x.k(3,i);x.virt(V,'setId','V',('I',),2,3);x.virt(V,'setOnClickListener','V',(L,),2,p)
 x.k(3,0);x.k(4,8);x.virt(V,'setPadding','V',('I','I','I','I'),2,3,4,3,4)
 x.k(3,-1);x.k(4,-2);x.virt(VG,'addView','V',(V,'I','I'),1,2,3,4)
x.virt(VG,'addView','V',(V,),0,1);x.virt(ACT,'setContentView','V',(V,),p,0);x.ret()
x=code('onResume','V',(),1,1,1);x.sup(ACT,'onResume','V',(),0);x.direct(A,'refresh','V',(),0);x.ret()
x=code('refresh','V',(),7,1,2);p=6
x.permission(p,0,'denied');x.label('try')
x.virt(C,'getContentResolver',CR,(),p);x.result(0,True);x.s(1,'low_power');x.k(2,0);x.static(G,'getInt','I',(CR,STR,'I'),0,1,2);x.result(3)
x.iget(4,p,status);x.k(2,1);x.br(0x33,3,'poweroff',2);x.text(4,'Energiesparen aktiv',1);x.k(1,0xff00c56d);x.go('powercolor');x.label('poweroff');x.text(4,'Energiesparen aus',1);x.k(1,0xffaaaaaa);x.label('powercolor');x.virt(T,'setTextColor','V',('I',),4,1)
for key,field in [('ambient_tilt_to_wake',gesture),('ambient_touch_to_wake',touch)]:
 x.s(1,key);x.k(2,-1);x.static(G,'getInt','I',(CR,STR,'I'),0,1,2);x.result(3);x.iget(4,p,field);x.br(0x3a,3,key+'unknown');x.k(2,1);x.virt(V,'setEnabled','V',('Z',),4,2);x.br(0x32,3,key+'checked',2);x.k(2,0);x.label(key+'checked');x.virt(CB,'setChecked','V',('Z',),4,2);x.go(key+'done');x.label(key+'unknown');x.k(2,0);x.virt(CB,'setChecked','V',('Z',),4,2);x.virt(V,'setEnabled','V',('Z',),4,2);x.label(key+'done')
x.direct(A,'refreshWifi','V',(),p);x.label('endtry');x.ret();x.label('denied');x.statustext(p,'ADB-Freigabe fehlt');x.go('disable');x.label('catch');x.e(0x0d);x.statustext(p,'Lesen fehlgeschlagen');x.label('disable');x.k(1,0)
for field in [gesture,touch,wifi]:
 x.iget(0,p,field);x.virt(V,'setEnabled','V',('Z',),0,1)
x.ret();x.tryinfo=('try','endtry','catch')
x=code('onClick','V',(V,),8,2,1);p=6
x.permission(p,0,'denied');x.label('try');x.virt(C,'getContentResolver',CR,(),p);x.result(0,True);x.virt(V,'getId','I',(),7);x.result(2);x.k(3,3);x.br(0x33,2,'gesturebranch',3);x.cast(7,SW);x.virt(CB,'isChecked','Z',(),7);x.result(3);x.direct(A,'setWifi','V',('Z',),p,3);x.ret();x.label('gesturebranch');x.k(3,1);x.br(0x33,2,'touch',3);x.s(1,'ambient_tilt_to_wake');x.go('put');x.label('touch');x.s(1,'ambient_touch_to_wake');x.label('put');x.cast(7,SW);x.virt(CB,'isChecked','Z',(),7);x.result(3);x.static(G,'putInt','Z',(CR,STR,'I'),0,1,3);x.result(2);x.br(0x38,2,'failed');x.direct(A,'refresh','V',(),p);x.label('endtry');x.ret();x.label('denied');x.direct(A,'refresh','V',(),p);x.ret();x.label('catch');x.e(0x0d);x.label('failed');x.direct(A,'refresh','V',(),p);x.statustext(p,'Schreiben fehlgeschlagen');x.ret();x.tryinfo=('try','endtry','catch')
# WLAN methods: manager obtained from application context; no service or background loop.
x=code('manager',WM,(),3,1,2);p=2
x.virt(C,'getApplicationContext',C,(),p);x.result(0,True);x.s(1,'wifi');x.virt(C,'getSystemService',OBJ,(STR,),0,1);x.result(0,True);x.cast(0,WM);x.e(0x11)
x=code('refreshWifi','V',(),4,1,2);p=3
x.direct(A,'manager',WM,(),p);x.result(0,True);x.iget(1,p,wifi);x.virt(WM,'isWifiEnabled','Z',(),0);x.result(2);x.virt(CB,'setChecked','V',('Z',),1,2);x.k(2,1);x.virt(V,'setEnabled','V',('Z',),1,2);x.ret()
# setWifi: store original mediator, switch mediator off for enable, request Wi-Fi,
# then asynchronously check the real state and restore mediator on disable/failure.
x=code('setWifi','V',('Z',),10,2,2);p=8;want=9
x.label('try');x.virt(C,'getContentResolver',CR,(),p);x.result(0,True);x.s(1,'cw_disable_wifimediator');x.k(2,0);x.static(G,'getInt','I',(CR,STR,'I'),0,1,2);x.result(3);x.iputint(3,p,oldmed);x.iputint(want,p,wanted)
x.br(0x38,want,'request');x.k(2,1);x.static(G,'putInt','Z',(CR,STR,'I'),0,1,2);x.result(4);x.br(0x38,4,'failed')
x.label('request');x.direct(A,'manager',WM,(),p);x.result(4,True);x.virt(WM,'setWifiEnabled','Z',('Z',),4,want);x.result(5);x.br(0x38,5,'failed')
x.iget(4,p,wifi);x.k(5,0);x.virt(V,'setEnabled','V',('Z',),4,5);x.statustext(p,'WLAN wird umgeschaltet');x.iget(4,p,wifi);x.wide(5,5000);x.virt(V,'postDelayed','Z',(RUN,'J'),4,p,5,6);x.label('endtry');x.ret()
x.label('catch');x.e(0x0d);x.label('failed');x.direct(A,'restoreMediator','V',(),p);x.direct(A,'refresh','V',(),p);x.statustext(p,'WLAN abgelehnt');x.ret();x.tryinfo=('try','endtry','catch')
x=code('restoreMediator','V',(),5,1,2);p=4
x.label('try');x.virt(C,'getContentResolver',CR,(),p);x.result(0,True);x.s(1,'cw_disable_wifimediator');x.igetint(2,p,oldmed);x.static(G,'putInt','Z',(CR,STR,'I'),0,1,2);x.label('endtry');x.ret();x.label('catch');x.e(0x0d);x.ret();x.tryinfo=('try','endtry','catch')
x=code('run','V',(),7,1,1);p=6
x.label('try');x.direct(A,'manager',WM,(),p);x.result(0,True);x.virt(WM,'isWifiEnabled','Z',(),0);x.result(1);x.igetint(2,p,wanted);x.br(0x33,1,'failed',2);x.br(0x39,2,'done');x.virt(C,'getContentResolver',CR,(),p);x.result(0,True);x.s(1,'cw_disable_wifimediator');x.k(2,0);x.static(G,'putInt','Z',(CR,STR,'I'),0,1,2);x.result(3);x.br(0x38,3,'failed');x.label('done');x.direct(A,'refresh','V',(),p);x.label('endtry');x.ret();x.label('catch');x.e(0x0d);x.label('failed');x.direct(A,'restoreMediator','V',(),p);x.direct(A,'refresh','V',(),p);x.statustext(p,'WLAN nicht umgeschaltet');x.ret();x.tryinfo=('try','endtry','catch')
# Localized strings: exact locale variants first, then language and English fallback.
LOC='Ljava/util/Locale;'; ARR='[Ljava/lang/String;'
x=code('tr',STR,('I',),6,1,0x0a)
x.static(LOC,'getDefault',LOC,());x.result(0,True)
x.virt(LOC,'toLanguageTag',STR,(),0);x.result(1,True)
x.virt(LOC,'getLanguage',STR,(),0);x.result(2,True)
for prefix,lang in [('pt-BR','pt-BR'),('zh-Hant','zh-Hant'),('zh-TW','zh-Hant'),('zh-HK','zh-Hant'),('zh-MO','zh-Hant')]:
 x.s(3,prefix);x.virt(STR,'startsWith','Z',(STR,),1,3);x.result(4);x.br(0x39,4,'lang_'+lang)
for alias,lang in [('iw','he'),('in','id'),('no','nb'),('tl','fil')]:
 x.s(3,alias);x.virt(STR,'equals','Z',(OBJ,),2,3);x.result(4);x.br(0x39,4,'lang_'+lang)
for lang in ROWS:
 if lang in ('en','pt-BR','zh-Hant'):continue
 x.s(3,lang);x.virt(STR,'equals','Z',(OBJ,),2,3);x.result(4);x.br(0x39,4,'lang_'+lang)
x.go('lang_en')
for lang,vals in ROWS.items():
 x.label('lang_'+lang);x.s(0,'\n'.join(vals));x.go('split')
x.label('split');x.s(1,'\n');x.k(2,-1);x.virt(STR,'split',ARR,(STR,'I'),0,1,2);x.result(0,True)
x.e(0x46,0|5<<8);x.e(0x11)
# DEX sections
ss=sorted(strings);si={v:i for i,v in enumerate(ss)};ts=sorted(types,key=si.get);ti={v:i for i,v in enumerate(ts)};ps=sorted(protos,key=lambda p:(ti[p[0]],tuple(ti[t] for t in p[1])));pi={v:i for i,v in enumerate(ps)};ms=sorted(methods,key=lambda x:(ti[x[0]],si[x[1]],pi[x[2:]]));mi={v:i for i,v in enumerate(ms)};fs=sorted(fields,key=lambda x:(ti[x[0]],si[x[1]],ti[x[2]]));fi={v:i for i,v in enumerate(fs)};idx={'s':si,'t':ti,'m':mi,'f':fi}
so=112;to=so+4*len(ss);po=to+4*len(ts);fo=po+12*len(ps);mo=fo+8*len(fs);co=mo+8*len(ms);dataoff=co+32;buf=bytearray(dataoff);maps=[(0,1,0),(1,len(ss),so),(2,len(ts),to),(3,len(ps),po),(4,len(fs),fo),(5,len(ms),mo),(6,1,co)]
def align():buf.extend(b'\0'*((-len(buf))%4))
def add(b):off=len(buf);buf.extend(b);return off
assert all('\0' not in s and all(ord(c)<=0xffff for c in s) for s in ss)
strfirst=len(buf);sdo={s:add(ul(len(s.encode('utf-16le'))//2)+s.encode('utf8')+b'\0') for s in ss};maps.append((0x2002,len(ss),strfirst))
# all unique nonempty parameter and interface type lists, contiguous aligned
interfaces=tuple(sorted((L,RUN),key=ti.get));lists=sorted({p for r,p in ps if p}|{interfaces},key=lambda p:tuple(ti[t] for t in p));align();first=len(buf);lo={}
for p in lists:align();lo[p]=add(P(len(p))+H(*(ti[t] for t in p)))
maps.append((0x1001,len(lists),first));align();first=len(buf);codeoffs={}
for k,(x,flags) in sorted(codes.items(),key=lambda z:mi[z[0]]):align();codeoffs[k]=add(x.encode(idx))
maps.append((0x2001,len(codes),first));cdata=len(buf);direct=[k for k in codes if k[1] in ('<init>','refresh','manager','refreshWifi','setWifi','restoreMediator','tr')];virtual=[k for k in codes if k not in direct];buf+=ul(0)+ul(len(ownfields))+ul(len(direct))+ul(len(virtual))
last=0
for field in sorted(ownfields,key=fi.get):
 i=fi[field];buf+=ul(i-last)+ul(2);last=i
for seq in (direct,virtual):
 last=0
 for k in sorted(seq,key=mi.get):i=mi[k];buf+=ul(i-last)+ul(codes[k][1])+ul(codeoffs[k]);last=i
maps.append((0x2000,1,cdata));align();mapoff=len(buf);maps.append((0x1000,1,mapoff));buf+=P(len(maps))
for t,n,o in sorted(maps,key=lambda x:x[2]):buf+=H(t,0)+P(n,o)
for i,s in enumerate(ss):buf[so+4*i:so+4*i+4]=P(sdo[s])
for i,t in enumerate(ts):buf[to+4*i:to+4*i+4]=P(si[t])
for i,(r,p) in enumerate(ps):short=lambda t:t if len(t)==1 else 'L';buf[po+12*i:po+12*i+12]=P(si[short(r)+''.join(map(short,p))],ti[r],lo.get(p,0))
for i,(c,n,t) in enumerate(fs):buf[fo+8*i:fo+8*i+8]=H(ti[c],ti[t])+P(si[n])
for i,(c,n,r,p) in enumerate(ms):buf[mo+8*i:mo+8*i+8]=H(ti[c],pi[(r,p)])+P(si[n])
buf[co:co+32]=P(ti[A],0x11,ti[ACT],lo[interfaces],0xffffffff,0,cdata,0)
buf[:8]=b'dex\n035\0';buf[32:112]=P(len(buf),112,0x12345678,0,0,mapoff,len(ss),so,len(ts),to,len(ps),po,len(fs),fo,len(ms),mo,1,co,len(buf)-dataoff,dataoff);buf[12:32]=hashlib.sha1(buf[32:]).digest();buf[8:12]=P(zlib.adler32(buf[12:])&0xffffffff);dex=bytes(buf)
# Binary AndroidManifest.xml
NO=0xffffffff; uri='http://schemas.android.com/apk/res/android'; attrs={'label':0x01010001,'name':0x01010003,'exported':0x01010010,'minSdkVersion':0x0101020c,'versionCode':0x0101021b,'versionName':0x0101021c,'targetSdkVersion':0x01010270,'allowBackup':0x01010280,'required':0x0101028e,'supportsRtl':0x010103af}; xs=sorted(attrs,key=attrs.get); nodes=[]
def xi(s):
 if s is None:return NO
 if s not in xs:xs.append(s)
 return xs.index(s)
def chunk(t,hs,body):return H(t,hs)+P(8+len(body))+body
def node(t,ext):return chunk(t,16,P(1,NO)+ext)
def start(tag,a=()):
 aa=[]
 for name,val,android in sorted(a,key=lambda z:attrs.get(z[0],0) if z[2] else 0):
  ns=xi(uri) if android else NO;name=xi(name)
  if isinstance(val,bool):raw=NO;typ=0x12;d=NO if val else 0
  elif isinstance(val,int):raw=NO;typ=0x10;d=val
  else:raw=xi(val);typ=3;d=raw
  aa.append(P(ns,name,raw)+H(8)+bytes([0,typ])+P(d))
 nodes.append(node(0x102,P(NO,xi(tag))+H(20,20,len(aa),0,0,0)+b''.join(aa)))
def end(tag):nodes.append(node(0x103,P(NO,xi(tag))))
nodes.append(node(0x100,P(xi('android'),xi(uri))))
start('manifest',[('package','de.dimatrix.powertuner.wifi',False),('versionCode',5,True),('versionName','1.4',True)])
start('uses-sdk',[('minSdkVersion',26,True),('targetSdkVersion',28,True)]);end('uses-sdk')
start('uses-feature',[('name','android.hardware.type.watch',True),('required',True,True)]);end('uses-feature')
start('uses-permission',[('name','android.permission.WRITE_SECURE_SETTINGS',True)]);end('uses-permission')
for perm in ('android.permission.ACCESS_WIFI_STATE','android.permission.CHANGE_WIFI_STATE'):
 start('uses-permission',[('name',perm,True)]);end('uses-permission')
start('application',[('label','Dimatrix Power Tuner',True),('allowBackup',False,True),('supportsRtl',True,True)])
start('activity',[('name','de.dimatrix.powertuner.wifi.MainActivity',True),('exported',True,True)])
start('intent-filter');start('action',[('name','android.intent.action.MAIN',True)]);end('action');start('category',[('name','android.intent.category.LAUNCHER',True)]);end('category');end('intent-filter');end('activity');end('application');end('manifest');nodes.append(node(0x101,P(xi('android'),xi(uri))))
sp=bytearray();offs=[]
for s in xs:
 offs.append(len(sp));b=s.encode('utf8');assert len(b)<128;sp+=bytes([len(s),len(b)])+b+b'\0'
sp+=b'\0'*((-len(sp))%4)
pool=chunk(1,28,P(len(xs),0,0x100,28+4*len(xs),0)+P(*offs)+sp);rmap=chunk(0x180,8,P(*(attrs[s] for s in xs[:len(attrs)])));manifest=chunk(3,8,pool+rmap+b''.join(nodes))
# ZIP and APK v2 signature
raw=io.BytesIO()
with zipfile.ZipFile(raw,'w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('AndroidManifest.xml',manifest);z.writestr('classes.dex',dex)
unsigned=raw.getvalue();e=unsigned.rfind(b'PK\x05\x06');cd=st.unpack_from('<I',unsigned,e+16)[0]
def digest(sections):
 chunks=[]
 for sec in sections:
  for i in range(0,len(sec),1048576):
   c=sec[i:i+1048576];chunks.append(hashlib.sha256(b'\xa5'+P(len(c))+c).digest())
 return hashlib.sha256(b'\x5a'+P(len(chunks))+b''.join(chunks)).digest()
def lp(x):return P(len(x))+x
keypath=os.environ.get('DIMATRIX_SIGNING_KEY',str(Path(__file__).with_name('dimatrix-signing.pem')))
if os.path.exists(keypath):
 key=serialization.load_pem_private_key(open(keypath,'rb').read(),password=None)
else:
 key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
 fd=os.open(keypath,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
 with os.fdopen(fd,'wb') as kf:kf.write(key.private_bytes(serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption()))
certpath=keypath+'.cert.der'
if os.path.exists(certpath):
 cert=x509.load_der_x509_certificate(open(certpath,'rb').read())
else:
 name=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'Dimatrix Power Tuner local build')]);now=datetime.datetime.now(datetime.timezone.utc);cert=x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(now-datetime.timedelta(days=1)).not_valid_after(now+datetime.timedelta(days=3650)).sign(key,hashes.SHA256())
 with open(certpath,'wb') as cf:cf.write(cert.public_bytes(serialization.Encoding.DER))
cert_der=cert.public_bytes(serialization.Encoding.DER);pub=key.public_key().public_bytes(serialization.Encoding.DER,serialization.PublicFormat.SubjectPublicKeyInfo)
alg=0x0103;dg=digest([unsigned[:cd],unsigned[cd:e],unsigned[e:]]);signed=lp(lp(P(alg)+lp(dg)))+lp(lp(cert_der))+lp(b'');sig=key.sign(signed,padding.PKCS1v15(),hashes.SHA256());signer=lp(signed)+lp(lp(P(alg)+lp(sig)))+lp(pub);value=lp(lp(signer));pair=Q(4+len(value))+P(0x7109871a)+value;size=len(pair)+24;block=Q(size)+pair+Q(size)+b'APK Sig Block 42';endrec=bytearray(unsigned[e:]);st.pack_into('<I',endrec,16,cd+len(block));apk=unsigned[:cd]+block+unsigned[cd:e]+endrec
out=os.environ.get('DIMATRIX_APK_OUT',str(Path(__file__).with_name('Dimatrix_Power_Tuner.apk')));open(out,'wb').write(apk)
# structural and cryptographic verification from output
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None;d=z.read('classes.dex');a=z.read('AndroidManifest.xml');assert d==dex and a==manifest
assert hashlib.sha1(d[32:]).digest()==d[12:32] and zlib.adler32(d[12:])&0xffffffff==st.unpack_from('<I',d,8)[0]
E=apk.rfind(b'PK\x05\x06');CD=st.unpack_from('<I',apk,E+16)[0];assert apk[CD-16:CD]==b'APK Sig Block 42';sz=st.unpack_from('<Q',apk,CD-24)[0];start=CD-sz-8;assert start==cd;assert st.unpack_from('<Q',apk,start)[0]==sz
readlp=lambda b,o:(b[o+4:o+4+st.unpack_from('<I',b,o)[0]],o+4+st.unpack_from('<I',b,o)[0]);val=apk[start+20:CD-24];seq,_=readlp(val,0);sg,_=readlp(seq,0);sd,o=readlp(sg,0);sigs,o=readlp(sg,o);pk,o=readlp(sg,o);sigrec,_=readlp(sigs,0);signature,_=readlp(sigrec,4);dgseq,o=readlp(sd,0);certseq,o=readlp(sd,o);dg_record,_=readlp(dgseq,0);stored,_=readlp(dg_record,4);certbytes,_=readlp(certseq,0);cert2=x509.load_der_x509_certificate(certbytes);assert cert2.public_key().public_bytes(serialization.Encoding.DER,serialization.PublicFormat.SubjectPublicKeyInfo)==pk;cert2.public_key().verify(signature,sd,padding.PKCS1v15(),hashes.SHA256());patched=bytearray(apk[E:]);st.pack_into('<I',patched,16,start);assert digest([apk[:start],apk[CD:E],patched])==stored
print('APK',len(apk),'bytes, DEX',len(dex),'bytes, manifest',len(manifest),'bytes; ZIP, DEX checksums, v2 signature and content digest verified');print('SHA256',hashlib.sha256(apk).hexdigest());print('methods',len(ms),'defined',len(codes),'strings',len(ss))
