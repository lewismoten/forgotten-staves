from build import *
def write(name,order):
 mf=mido.MidiFile(ticks_per_beat=480)
 for hand in (1,2):
  tr=mf.add_track('Right' if hand==1 else 'Left')
  tr.append(mido.Message('program_change',channel=hand-1,program=0))
  if hand==1:
   tr.append(mido.MetaMessage('set_tempo',tempo=500000))
   tr.append(mido.MetaMessage('time_signature',numerator=2,denominator=4))
  events=[];clock=0;vol=68
  for i in order:
   if i in [1,4,13,21,30,33,38,46,55,58,59,75,79,83,91,95,108]:vol={1:52,13:58,30:55,38:65,59:55,79:59,91:56,95:66}.get(i,92)
   if hand==1:events.append((clock,0,mido.MetaMessage('marker',text='m'+str(i))))
   for j,seq in enumerate(bars[i]):
    if stave(i,j)!=hand:continue
    pos=clock
    for k,(ch,d) in enumerate(seq):
     ticks=d*40
     actual=ticks or 48
     if k and seq[k-1][1]==0:actual-=48
     link=tie(i,j,k)
     for p in ch:
      num=(int(p[-1])+1)*12+'C D EF G A B'.index(p[0])+('#' in p)-('b' in p)
      for start in [True,False]:
       if link==('stop' if start else 'start'):continue
       end=actual if i not in (14,39,77,78,85,86,89,90) else int(.62*actual)
       events.append((pos if start else pos+end,2 if start else 1,mido.Message('note_on' if start else 'note_off',channel=hand-1,note=num,velocity=vol-12*(hand-1) if start else 0)))
     pos+=actual
    assert pos==clock+length(i)*40
   clock+=length(i)*40
  last=0;active=set()
  for tick,priority,msg in sorted(events,key=lambda e:e[:2]):
   if priority==1:active.remove(msg.note)
   if priority==2:
    assert msg.note not in active,(tick,msg)
    active.add(msg.note)
   tr.append(msg.copy(time=tick-last));last=tick
  assert not active
  tr.append(mido.MetaMessage('end_of_track',time=clock-last))
 mf.save(base+name+'.mid')
 print(name,mido.MidiFile(base+name+'.mid').length)
linear=list(range(1,112))
write('-written',linear)
write('',linear[:37]+linear[29:36]+linear[37:]+linear[12:36]+linear[37:54])
