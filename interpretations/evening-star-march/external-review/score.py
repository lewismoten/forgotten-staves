"""Note ledger from the five plates. See README for syntax and editorial details."""
bars = {}
def bar(n, right, left, inner='', low='', cue=''):
    assert n not in bars
    bars[n] = {v:s for v,s in enumerate([right,inner,left,low,cue],1) if s}

def copy(n,src,**changes):
    row = dict(zip(('right','inner','left','low','cue'), (bars[src].get(i,'') for i in range(1,6))))
    bar(n,**{**row,**changes})

# 0003, introductory upbeat and four bars
bar(1,'A3A4','A2')
bar(2,'D4F4A4D5:3 G4E5:1 A4F5 E4A4C#5','D2D3:3 B2B3:1 A2A3 G2G3')
bar(3,'F4A4D5 B3D4G4 D4F4A4 E4G4B4','F2F3 G2G3 F2F3 E2E3')
bar(4,'D4F4A4 r A4C#5E5A5 r','A1A2 r A2C#3E3A3 r')
bar(5,'F4A4D5 r r A3.','D3 F3A3 A2 D3F3')
# espressivo
bar(6,'D4:3( E4:1 F4:3 G4:1)','D2 D3F3A3 A2 D3F3A3')
bar(7,'A4( D5) C5. B4.','D2 D3F3A3 G2 D3G3B3')
bar(8,'C5:g B4 r A4:4>~','D2 D3F3B3 F2 D3F3A3')
bar(9,'A4:6 A3','D2 D3F3A3 F2 D3F3')
copy(10,6)
copy(11,7)
copy(12,8,left='E2 E3G#3D4 C2 E3A3C4')
bar(13,'A4:3 G#4:1 A4:3 Bn4:1','A2 E3A3C4 C3 E3A3C4')
copy(14,13,right='C5:3 Bn4:1 A4:3 C5:1')
bar(15,'Bn4:3 A4:1 G#4:3 Bn4:1','G#2 E3G#3D4 E2 E3G#3D4')
bar(16,'A4 r E4E5:4>~','A2 E3A3C4 C2C3 E3A3C4')
bar(17,'E4E5:3 G4:1 A4:3 Bb4:1','C#2C#3 E3A3C#4 G2 E3A3C#4')
bar(18,'A4:3 G4:1 F4:3 A4:1','F2 F3A3D4 D3 F3A3D4')
bar(19,'G4:3 F4:1 E4:3 A4:1','E3 G3A3C#4 A2 E3A3C#4')
bar(20,'D4:3 G#3:1@> A3@> B3@>','D3:3 G#2:1 A2 B2',inner='D4:8')
bar(21,'A3@> G3@> F3@> A3>','A2 G2 F2 E2E3>')
bar(22,'A3@ r D5F5. C5E5.','A2> B2B3> Bn2Bn3> C3C4>')
# 0004, brillante
bar(23,'B4D5:4( D5F5). C5E5.','E3 G3B3C4 C3 G3B3C4')
bar(24,'G4B4:4>( C5E5). B4D5.','E3 G3B3C4 C3 E3G3B3')
bar(25,'A4C5. r A4F5A5:4>~','F3 A3C4F4 C3 A3C4F4')
copy(26,25,right='A4F5A5:4 E5G5. D5F5.')
bar(27,'C5E5. r D5B5D6:4>~','G3 B3C4E4 C3 B3C4E4')
bar(28,'D5B5D6:4 A5C6 G5B5','E3 G3B3C4 C3 E3G3C4')
copy(29,25,right='F5A5 r F5A5F6:4>~')
bar(30,'F5A5F6:4 D5F5. C5E5.','A2A3 B2B3 Bn2Bn3 C3C4')
copy(31,23)
copy(32,24,right='G4B4:4( C5E5). B4D5.')
bar(33,'A4C#5 r A4C#5E5A5:4>~','A1A2 E3A3C#4 C#2C#3:4(')
bar(34,'A4F5A5:4 E5G#5 D5F#5','D2D3) F#3A3D4 C#2C#3 D2D3')
bar(35,'E5 A5 A4 D5','E2E3 E3A3C#4 D2D3 A3D4',inner='C#5:4 F#4 Fn4')
bar(36,'E4C#5:6 D4Bn4','Bn2 E3G3D4 E2 E3G#3Bn3')
bar(37,'A3A4:8~','A1A2:3 Bn1Bn2:1 C2C3> C#2C#3>')
bar(38,'A3A4 r D5F5 C5E5','A1A2> Bb1Bb2> Bn1Bn2> Cn2Cn3>')
bar(39,'C#4A4:8~','A2A3:3 G#2G#3:1 A2A3 Bb2Bb3')
bar(40,'C#4A4 r r A3','A2A3 Gn2Gn3 F2F3 E2E3')
# Restatement, small differences from the first strain
for n in range(41,55):
    copy(n,n-35,**{
        43:dict(right='C5:g B4 r A4:4~'),
        49:dict(left='A2 E3A3C4 A2 E3A3C4'),
        51:dict(left='A2 E3A3C4 C3( E3A3C4',low='s:4 C2:4('),
        52:dict(left='C#3) E3A3C#4 G2 E3A3C#4',low='C#2:4) s:4')
    }.get(n,{}))
bar(55,'D4:8~','D3 F3A3 A2 F3A3')
bar(56,'D4 r E5:4>t( D5:j E5:j)','D3F3A3 r C3E3G3B3:4>')
bar(57,'F5 r r:4','F3A3 r F3A3C4 r')
bar(58,'r:4 C4:3 C4:1','F3A3C4 r F3A3 r')
# 0005, Trio. T = sixteenth in a group of three in the time of two.
tonic = 'F3A3C4 r F3A3C4 r'
bugle = 'F4:3 C4:1 F4:3 A4:1'
calls = 'C4:4 C4:3 C4:1'
bar(59,'F4:8~',tonic)
bar(60,bugle,tonic)
bar(61,'F4:8',tonic)
bar(62,calls,'F3A3 r F3A3 r')
copy(63,59)
copy(64,60)
bar(65,'C5:8','C3E3G3C4 r C3E3G3C4 r')
bar(66,calls,'C3E3G3 r C3E3G3 r')
for i in range(3):
    copy(67+i,59+i)
bar(70,'C4:4 A4:3 C5:1',tonic)
bar(71,'F5:4 F4:3 A4:1',tonic)
bar(72,'C5:4 C4:3 A4:1','F3A3C4 r C3E3G3 r')
bar(73,'F4:8~','F3A3C4 A3C4 C3 A3C4')
bar(74,'F4:4 C4:3 C4:1','F3 A3C4 C3 A3')
moving = 'F3 A3C4 C3 A3C4'
turn = 'D5:T E5:T D5:T C5 '
for n,variant in enumerate([
    'r F5. E5. D5.',
    turn+'A4:4~',
    'A4 F5. E5. D5.',
    turn+'A4:4~',
    'A4( A5). G5. F5.',
    'F5:T G5:T F5:T E5 '+turn,
    'E5 E5:1( F5:1 G5) G5:1( A5:1',
    'B5:1 A5:1) G5:1. F5:1. E5:1. D5:1. C5:1. B4:1.',
    'A4( F5) E5. D5.',
    turn+'A4:4~',
    'A4( F5) E5. D5.',
    turn+'A4 F5:1( G5:1',
    'A5) A5:1( B5:1 C6) F5:1( G5:1',
    'A5) F5:1 A5:1 A5:g( G5:1)( F#5:1 G5:1 A5:1)',
    'F5 F4:1( A4:1) C5:1( F5:1 A5:1 C6:1)',
    'F6 r r:4',
],75):
    lh = {78:'F3 A3C4 C3 F3A3',81:'G3 B3C4 E3 B3C4',
          82:'G3 B3C4 C3 G3B3',88:'F3 A3C4 C3 E3G3B3',
          89:'F3 A3C4 C3 F3A3C4',90:'F3A3C4 r r A1A2'}.get(n,moving)
    copy(n,n-16,left=lh,cue=variant,**({'right':'F4 r r:4'} if n==90 else {}))
# 0006, octave calls, changes of local harmony. '?' flags supplied flats.
bar(91,'r A3A4> D4D5:4>~','D2D3:6> E2E3>')
bar(92,'D4D5 C#4A4C#5> D4A4D5> E4A4C#5E5>','F2F3:6> G2G3>')
bar(93,'F4A4D5F5> G#5:1( A5:1 B5:1 Bn5:1 C6:1 C#6:1','A2A3 r A2C#3E3A3:4>')
bar(94,'D6) r r:4','D3F3A3 r r C2C3>')
bar(95,'r C4C5> F4F5:4>~','F2F3:6> G2G3>')
bar(96,'F4F5 En4G4C5En5> F4Ab4C5F5> G4C5E5G5>','Ab2Ab3:6> B2B3>')
bar(97,'Ab4C5F5Ab5> Bn5:1( C6:1 C#6:1 D6:1 Eb6:1 En6:1','C3C4> r C3En3G3B3C4:4>')
bar(98,'F6) r F4F5:3( F4F5:1','F3Ab3C4 r r:4')
bar(99,'F4F5:4 En4En5:3 F4F5:1','An2An3 A3C4 C3 F3A3C4')
bar(100,'Gb4Gb5:4 F4F5:3 En4En5:1','A2 F3A3C4E4 F2 F3A3C4E4')
bar(101,'Gb4Gb5)> r F4F5:4>~','B2 F3B3Db4 Db3 F3B3Db4')
copy(102,101,right='F4F5:4 Eb5:3( Db5:1')
bar(103,'C5:4 Bn4:3 C5:1','En3 G3B3C4 C3 G3B3C4')
copy(104,103,right='Db5:4 C5:3 B4:1')
bar(105,'Ab4) r F4:4>~','F3 Ab3C4 C3 F3Ab3C4')
bar(106,'F4:4 Ab4C5:3( B4Db5:1','F3Ab3C4:4 r:4')
bar(107,'C5Eb5:4) Bn4Dn5:3( C5Eb5:1','Ab2 Eb3Ab3C4 Eb2? Eb3Ab3C4')
bar(108,'C5Ab5:4 Eb5G5:3) Db5F5:1(','C3 Eb3Ab3C4 Ab2 Eb3Ab3C4')
bar(109,'C5En5:4) Db5F5:3( Eb5G5:1','Db3 F3B3Db4 B2 F3B3Db4')
copy(110,109,right='G5B5:4 F5Ab5:3) Db5F5:1?(')
bar(111,'Db5F5 C5Eb5) C4Ab4?. F4Db5.','C3 Eb3Ab3C4 Eb3 F3Ab3Db4')
bar(112,'Eb4Cb5:6 D4B4','B2 Eb3G3Db4? Eb3 G3B3')
bar(113,'C4Ab4:8~','Ab2 Eb3Ab3 Eb2? C3Eb3Ab3')
bar(114,'C4Ab4 r C5En5:4t D5:j E5:j','Ab2C3Eb3Ab3 r C3En3G3B3:4>')
copy(115,57,left='F3An3 r F3A3C4 r')
copy(116,58,left=tonic)
# Bugle theme continues on 0007 at 123. Extra F3 at the end of 138.
for n in range(117,148):
    copy(n,n-58,**(dict(left='F3 A3C4 C3 F3A3C4') if n==138 else {}))
bar(148,'F4 r r','F3A3C4 r r',cue='F6 r r')

systems = {3:[1,6,10,14,18],4:[23,29,35,41,47,53],5:[59,65,72,79,85],
           6:[91,97,103,109,116],7:[123,130,137,143]}
# Directions given at sixteenth offsets. Hairpins use <, > and ! (stop).
marks = {
    1:{0:'f'},6:{0:'espressivo'},12:{4:'f'},13:{3:'<'},14:{8:'!'},
    15:{0:'cresc.'},16:{4:'sf'},17:{4:'dim.',7:'>'},19:{3:'!'},
    20:{0:'ff'},22:{4:'f'},23:{0:'f brillante'},26:{4:'<'},27:{2:'!'},
    29:{4:'ff'},30:{4:'f brillante'},37:{0:'f'},39:{0:'f',6:'dim.'},
    41:{0:'p espressivo'},48:{0:'<'},49:{4:'!'},50:{0:'cresc.'},
    51:{4:'sf'},52:{3:'dim.'},53:{4:'>'},54:{4:'!'},56:{4:'sf'},57:{2:'p'},
    59:{0:'TRIO.'},75:{0:'Variante Clarinets'},90:{6:'ff'},91:{0:'ff'},
    98:{4:'ff espressivo'},102:{4:'pp'},106:{4:'ff',7:'<'},108:{0:'!'},
    109:{0:'<'},110:{7:'!'},112:{6:'>'},113:{2:'!'},114:{4:'sf'},
    115:{2:'p'},116:{4:'Bugles'},133:{0:'Variante Clarinets'},148:{6:'D.C.'}
}
