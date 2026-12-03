import json, os, re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=re.compile(r'[^\W_]+')
def ws(t): return W.findall(t)
def nm(t): return list(dict.fromkeys(w for w in ws(t) if w[0].isupper() and w!='I'))
for f in os.listdir('/input'):
 if not f.endswith('.in'): continue
 d=json.load(open('/input/'+f,encoding='utf-8'))
 n,m,h,s=d['name'],d['mood'],d['history'],d['message']
 l={w.lower() for w in ws(s) if len(w)>2}
 r=[];c=''
 for x in h:
  if x[:11]=='companion: ': c=x[11:]
  elif x[:6]=='user: ' and l&{w.lower() for w in ws(x[6:])}:
   r+=[y for y in nm(x[6:]) if y not in r]
 p=n+', '+M[m]+'! '+('I hear you about '+' and '.join(r)+'.' if r else 'I hear you, and I am here.')
 if [w.lower() for w in ws(p)]==[w.lower() for w in ws(c)]: p=p[:-1]+' always.'
 os.makedirs('/output',exist_ok=True)
 open('/output/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':p,'remember':nm(s)[:10]})+'\n')
