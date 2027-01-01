from lxml import etree as E
from pathlib import Path
import re,mido
from audit import read,show
base='out/Argus-Galop'
bars={}
for i,line in enumerate(open('notes'),1):
 bars[i]=[]
 for j,v in enumerate(line.strip().split('/')):
  if v.isdigit():bars[i].append(bars[int(v)][j]);continue
  if v.startswith('!'):
   v=' '.join(p+':3 '+p[:-1]+str(int(p[-1])+1)+':3' for p in re.findall('[A-G][#b]?\\d',v))
  seq=[]
  for x in v.split():
   chord,_,d=x.partition(':')
   seq.append((re.findall('[A-G][#b]?\\d',chord),0 if x.startswith('^') else int(d or 6)))
  bars[i].append(seq)
def length(i):return {12:18,13:6,74:12,75:12,111:18}.get(i,24)
def stave(i,j):return 1 if j==0 or (j==2 and 30<=i<=34) else 2
def add(p,tag,val=None,**kw):
 n=E.SubElement(p,tag,kw)
 if val!=None:n.text=str(val)
 return n
root=E.Element('score-partwise',version='4.0')
add(add(root,'work'),'work-title','Argus Galop')
add(root,'movement-title','Argus Galop')
idn=add(root,'identification');add(idn,'creator','Ethelbert Baron',type='composer')
add(idn,'source','Geo. von Kameke, Brooklyn, 1874. Plate G. von K. 64, pages 2–5.')
pl=add(add(root,'part-list'),'score-part',id='P1');add(pl,'part-name','Piano')
part=add(root,'part',id='P1')
ties={(8,2),(15,0),(17,0),(23,0),(25,0),(40,0),(42,0),(48,0),(50,0),(59,1),(60,1),(63,1),(64,1),(67,1),(68,1)}
starts=[1,7,13,19,25,31,37,43,49,55,61,67,73,79,85,91,96,101,106]
def tie(i,j,k):
 if (i,j) in ties and k==(0 if j else 2 if i in [15,23,40,48] else 1):return 'start'
 if j==1 and (i,j) in ties and k==1:return 'stop'
 if j!=1 and (i-1,j) in ties and k==0:return 'stop'
def direction(tag,value=None,below=False,**kwargs):
 dr=add(m,'direction',placement='below' if below else 'above')
 item=add(add(dr,'direction-type'),tag,value,**kwargs)
 add(dr,'staff',1)
 return item
for i,voices in bars.items():
 m=add(part,'measure',number=str(i),implicit='yes' if length(i)!=24 else 'no')
 if i in starts[1:]:add(m,'print',**{'new-page' if i in [25,55,85] else 'new-system':'yes'})
 if i in [30,37,38]:
  b=add(m,'barline',location='left')
  if i==30:add(b,'bar-style','heavy-light');add(b,'repeat',direction='forward')
  else:add(b,'ending',number=str(i-36),type='start')
 if i in [1,13,55,75,92,95]:
  a=add(m,'attributes')
  if i==1:add(a,'divisions',12)
  if i!=13:add(add(a,'key'),'fifths',0 if i in (55,92) else 1)
  if i in (1,55):
   t=add(a,'time');add(t,'beats',2);add(t,'beat-type',4)
  if i==1:
   add(a,'staves',2)
   for j,s in enumerate('GF',1):
    c=add(a,'clef',number=str(j));add(c,'sign',s);add(c,'line',j+1)
  if i==95:
   c=add(a,'clef',number='2');add(c,'sign','F');add(c,'line',4)
 if i in (1,13,55,59,96,111):direction('words',{1:'Introduction',13:'GALOP',55:'TRIO',59:'scherzo',96:'la Melodia bel marcata',111:'Galop D.C.'}[i])
 if i==1:direction('words','Ethelbert Baron   ·   1874')
 for j,seq in enumerate(voices):
  s=stave(i,j)
  if j:add(add(m,'backup'),'duration',length(i))
  t=0
  state={}
  beams={}
  for level in (1,2):
   groups={}
   clock=0
   for ix,(ps,du) in enumerate(seq):
    if ps and du and du<= (9 if level==1 else 3):
     span=6 if du==2 else 12 if (i>=92 or i in [37,38,75,76,84] or any(dd==2 for pp,dd in seq)) else 24
     groups.setdefault((span,clock//span),[]).append(ix)
    clock+=du
   for group in groups.values():
    for pos,ix in enumerate(group):
     left=pos>0 and group[pos-1]==ix-1
     right=pos+1<len(group) and group[pos+1]==ix+1
     if left or right:beams[ix,level]='continue' if left and right else 'begin' if right else 'end'
     elif level==2 and (ix,1) in beams:beams[ix,2]='backward hook' if beams[ix,1]!='begin' else 'forward hook'

  for k,(ch,d) in enumerate(seq):
   if not j:
    dyn={(1,0):'p',(4,0):'f',(13,0):'p',(21,3):'f',(30,0):'p',(33,0):'f',(37,0):'f',(38,0):'f',(38,4):'p',(46,3):'f',(55,0):'f',(58,2):'ff',(58,5):'p',(75,0):'ff',(79,1):'p',(83,1):'ff',(91,1):'p',(95,0):'fz',(95,4):'p',(108,0):'f'}.get((i,k))
    if dyn:add(direction('dynamics',below=True),dyn)
    if (i,k) in [(3,0),(21,1),(46,1),(87,0)]:direction('octave-shift',type='down',size='8')
    if (i,k) in [(5,1),(21,3),(46,3),(89,0)]:direction('octave-shift',type='stop',size='8')
    if (i,k) in [(2,0),(4,0),(86,0),(88,1),(90,0),(91,0),(104,4),(108,0)]:
     direction('wedge',below=True,type='diminuendo' if i==90 else 'crescendo' if i in (2,86,104) else 'stop')
   if i==92 and j==1 and k==1:
    c=add(add(m,'attributes'),'clef',number='2');add(c,'sign','G');add(c,'line',2)
   for h,p in enumerate(ch or ['']):
    n=add(m,'note')
    if not d:add(n,'grace',slash='yes')
    if h:add(n,'chord')
    if p:
     q=add(n,'pitch');add(q,'step',p[0])
     if len(p)>2:add(q,'alter',1 if '#' in p else -1)
     add(q,'octave',p[-1])
    else:add(n,'rest')
    if d:add(n,'duration',d)
    link=tie(i,j,k)
    if link:add(n,'tie',type=link)
    add(n,'voice',j+1)
    add(n,'type',{0:'eighth',2:'16th',3:'16th',6:'eighth',9:'eighth',12:'quarter',18:'quarter',24:'half'}[d])
    if d in [9,18]:add(n,'dot')
    if p:
     key=p[0]+p[-1]
     alt=p[1:-1]
     prev=state.get(key,'#' if p[0]=='F' and (i<55 or 75<=i<=91) else '')
     if prev!=alt or (i==2 and p[0]=='C') or (i==9 and p[0]=='C') or (i==81 and p[0]=='C' and j and k==1):
      add(n,'accidental',{'#':'sharp','b':'flat','':'natural'}[alt])
     state[key]=alt
    if d==2:
     tm=add(n,'time-modification');add(tm,'actual-notes',3);add(tm,'normal-notes',2)
    if len(voices)>2 and (j==2 or s==stave(i,2)):add(n,'stem','down' if j==2 else 'up')
    add(n,'staff',s)
    if not h:
     for level in [1,2]:
      if (k,level) in beams:add(n,'beam',beams[k,level],number=str(level))
    no=E.Element('notations')
    if link:add(no,'tied',type=link)
    if not h:
     if d==2 and t%6!=2:add(no,'tuplet',type='start' if t%6==0 else 'stop')
     if j==0 and i in (59,60,63,64,67,68,71,72) and k<2:
      add(no,'slur',type='stop' if k else 'start',number='1')
     if j==1 and (i,k) in ((92,1),(94,0)):add(no,'slur',type='start' if i==92 else 'stop',number='2')
     if i==12:add(no,'fermata')
     if j==0 and (i in [14,39,77,78,85,86,89,90] or (i in (21,46) and k in (1,2)) or i in [87,88]):add(add(no,'articulations'),'accent' if i in [21,46,87,88] else 'staccato')
    if len(no):n.append(no)
   t+=d
  assert t==length(i),(i,j,t)
 if i in [12,29,37,38,54,58,74,91,111]:
  b=add(m,'barline',location='right')
  add(b,'bar-style','light-heavy' if i in (37,54,111) else 'light-light' if i!=38 else 'regular')
  if i in (37,38):add(b,'ending',number=str(i-36),type='stop' if i==37 else 'discontinue')
  if i==37:add(b,'repeat',direction='backward')
E.ElementTree(root).write(base+'.musicxml',pretty_print=True,encoding='UTF-8',xml_declaration=True)
