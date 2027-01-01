"""Hand entry. A letter and octave use the current signature; n, - and #
override it on this note only. Concatenation stacks pitches. A slash
separates a crushed note from its principal, ~ ties forward, . repeats.
Durations in sixteenths, t = triplet sixteenth. | divides voices.
"""
bars = []
def add(r, l):
    bars.append((r,l))

def copy(n, r=None, l=None):
    a,b = bars[n-1]
    add(r or a, l or b)

def line(d, pitches):
    return d+' '+pitches

def four(p):
    return line('2222',p)

# 002, first system
E = 'g3b3e4'
B = 'a3b3d4'
eb = four(f'e3 {E} b2 {E}')
bb = four(f'f3 {B} b2 {B}')
low = four(f'e2 {E} b2 {E}')
add('21122 r g4b4e5g5 . . a-4d5f5','62 e3e4 bn2bn3')
add('21122 r g4c5e5 . . f4bn4d5','62 c3c4 g2g3')
add('21122 r c4e4c5 . . d-4g4b4','62 a2a3 en2en3')
add('21122 r c4f4a4 . c4e4g4 c4e4f4','422 f2f3 g2g3 a2a3')
add('21122 r e4g4b4 . e4a4 e4f#4an4','422 b2b3 c3c4 c-3c-4')
add('21122 e4g4b4 d4f4bn4 . d4a4c5 d4a4d5',four('b2b3 a2a3 f2f3 b1b2'))
# second system
add('224 e4g4e5 r r',four(f'e2e3 {E} b2 {E}'))
add('4211 r r g4 b4',eb)
add('2231 g4e5 . g4d5 g4b4',eb)
add('2231 g4d5 . g4c5 g4b4',eb)
add('21131 g4c5 g4b4 . g4d5 g4c5',four(f'e3 {E} e3 {E}'))
add('2111111 a4b4 b4 . c5 b4 an4 b4',bb)
# third
add('2231 a4f5 . a4e5 .',bb)
add('2231 f4a4e5 . f4a4d5 .',bb)
add('21131 f4a4d5 f4a4c5 . f4a4d5 f4a4c5',bb)
add('2111111 g4c5 g4b4 . an4 b4 c5 d5',f'224 e3 {E} {B}')
copy(9,l=low)
copy(10)
copy(11,l=eb)
# fourth
add('611 g4b4 c5 b4 | 62 _ g4','21122 en3 g3b3c4 . . r')
add('21122 b4d5 b4d5g5 b4d5 b4d5g5 b4d5f5',four('f3 b3d4 f3 b3d4'))
add('21122 an4c5 an4c5g5 an4c5 an4c5g5 an4c5f5',four('f2 f3c4e4 . .'))
add('2111111 f4 en4 f4 f#4 g4 g#4 an4',bars[21][1])
add('211211 b4 b4b5 . . . .',four('b3d4 f4a-4 e4g4 b3f4'))
add('2231 b5/e5e6 b5/e5e6 g5/d5d6 g5/b4b5',eb)
add('2231 g5/d5d6 g5/d5d6 g5/c5c6 g5/b4b5',eb)
# fifth
add('21131 g5/c5c6 g5/b4b5 b4b5 g5/d5d6 g5/c5c6',eb)
add('2111111 b4b5 b4 . c5 b4 an4 b4',bb)
copy(13,r='2231 a4f5 . a4e5 a4d5')
copy(14,r='2231 f4a4e5 . f4a4d5 f4a4c5')
copy(15)
add('2111111 g4b4 b4b5 . an4an5 b4b5 c5c6 d5d6',four(f'e2 {E} b2 {B}'))
add('2231 g5/e5e6 g5/e5e6 g5/d5d6 g5/b4b5',low)
assert len(bars)==33

# 003, first system. Bar 40 finishes on the following line.
F = '21122 f2 a3c4f4 . . r'
add('2231 g5/d5d6 g5/d5d6 g5/c5c6 g5/b4b5',eb)
add('2231 g5/d-5d-6 g5/d-5d-6 g5/c5c6 en5/b4b5',four(f'e3 {E} c3 b3c4en4'))
add('4211 a4a5~ a4a5 c5c6 .',F)
add('21131 c5c6 e5e6 . . c-5c-6',four('an2 an3e4f#4 . .'))
add('21131 b4b5 e5e6 . . an4an5',four('b2 b3e4g-4 . c-4e4g-4'))
add('2111111 b4b5 an4an5 b4b5 bn4bn5 c5c6 c#5c#6 d5d6',bb)
add(four('e5e6 b4d5b5 e5g5e6 b4'),four('e3 b2b3 e2e3 r'))
# second
add('3131 f4a4e5 f4a4d5 . .',bb)
add('3131 f4a4d5 f4a4c5 . .',bb)
add('21122 g4c5 g4b4 . f#4an4 g4b4',eb)
add('431 b4g5~ b4g5 b4g5',f'21122 e3 {E} . . {E}')
add('3122 an4g5 an4f5 . .',four('f3 an3c4e4 f3 an3c4e4'))
add('3122 a-4g5 a-4f5 . .',four(f'b2 {B} b2 {B}'))
add('21131 g4f5 g4e5 . f#4d5 f#4c5',four(f'e2 {E} e3 an3c4e4'))
# third
add('21122 g4b4 b4b5 . . e5',eb)
copy(41)
copy(42)
copy(43)
copy(44,l=f'21122 e2 {E} . . {E}')
add('3131 d-5g5b5 d-5g5 d-5g5c6 d-5g5b5',four('en3 g3b3c4 c3 b3c4en4'))
add('3122 c5f5b5 c5f5a5 c5f5b5 c5f5a5',four('f2 a3c4f4 a2 a3c4f4'))
# fourth
add('21122 b4g5 g4b4 . a4d5 a4d5f5',four(f'b2 {E} b2 {B}'))
copy(32,r="2111111 g4e5 b4b5 . an4an5 b4b5 c5c6 d5d6",l=four('e3b3e4 b3 f3 b2b3'))
for i in (25,26,27,28,29): copy(i)
# fifth
copy(30)
copy(31)
copy(32)
copy(33)
copy(34)
copy(35)
copy(36)
# sixth, new signature for the three-note lead-in
for i in (37,38,39): copy(i)
add('222 e5e6 b4d5b5 e5g5e6','222 e3 b2b3 e2e3')
add(four('a4a5 c4a4 . .'),four('a2a3 a2e3 . .'))
add(four('c4a4 . . e4'),'2222 a2e3 . . r')
add('21122 e4 e5c6e6 . . e4',four('a2 e3a3c4 e2 e3a3c4'))
assert len(bars)==75


# 004. The note shapes on this leaf are severely smeared. See reading log.
A = 'e3a3c4'
ab = four(f'a2 {A} e2 {A}')
ab_short = f'21122 a2 {A} . . r'
dom = 'e3g3d4'
dom_short = f'21122 b2 {dom} . . r'
# first system
add('2111111 e4 dn4 e4 f4 g4 a4 b4',ab)
add('21122 c5 c5a5c6 . . a4c5',ab)
add('11111111 a4c5 . b4d5 . bn4d5 . c5e5 .',
    four('a2 c3e3a3 e2 e3a3c4'))
add('41111 g4e5~ g4e5 d5 d5 b4',dom_short)
add('211211 g4 d5a5 . . dn5 e5',four(f'a2 {dom} e2 {dom}'))
# second system
add('41111 a4c5f5~ a4c5f5 e5 c5 a4',ab_short)
add('62 f4~ f4',ab_short)
copy(75)
copy(76)
copy(77,r='21122 c5 c5a5c6 . . b4c5')
copy(78,l=four('b2 e3g3b3 b2 g3b3e4'))
# third system
add('41111 b4g5~ b4g5 d5 b4 f4','21122 b2 f3b3d4 . . r')
add('21122 g4b4 b4g5 . . g4b4',four('b2 g3b3d4 g3b3d4 g3b3d4'))
add('2111111 b4 an4 b4 c5 b4 a4 f4',four('f3 a3b3d4 b2 a3b3d4'))
add('21122 e4 e4e5 . . .',four('f2f3 en2en3 d2d3 .'))
add('21122 e4e5 e5c6e6 . . e4e5',four(f'a1a2 {A} e2 {A}'))
add('2111111 e4e5 dn4dn5 e4e5 f4f5 g4g5 a4a5 b4b5',ab)
# fourth
copy(77,r='21122 c5c6 c5a5c6 . . a4c5')
copy(78)
copy(79)
copy(80,l=four(f'e2 {dom} b2 {dom}'))
copy(81)
copy(82,r='62 e4e5~ e4e5')
# fifth
copy(75,r='21122 e4e5 e5c6e6 . . e4e5')
copy(92)
copy(93,r='21122 c5c6 c5a5c6 . . c5c6')
add('11111111 b4b5 . . . bn4bn5 . a4f5 .',four('b2 b3e4 b2b3 c3c4'))
add('41111 a4f5~ a4f5 e5 d5 b4','21122 d3d4 a3c4f4 . . r')
add('41111 c5e5~ c5e5 d5 c5 b4','21122 c3 g3b3e4 . . r')
# sixth
flat_f = four('b2 e3g3d4 e2 e3g3d4')
add('2111111 e4e5 dn4dn5 e4e5 e4e5 . g4g5 e4e5',four('b2 f3d4 e2 e3c4'))
add('2111111 a4 g4g5 g-4g-5 f4f5 f-4f-5 e4e5 dn4dn5',
    '2111111 a3c4 g2g3 g-2g-3 f2f3 f-2f-3 e2e3 dn2dn3')
add('3122 e4b4d5e5 . . .','3131 e2e3 f2f3 g2g3 f2f3')
add('21122 r g4b4d5e5 . . .','422 e2e3~ e2e3 r')
add('3122 e4a4c5e5 . . .','3131 a2a3 b2b3 c3c4 b2b3')
add('21122 r a4c5e5 . . .','422 a2a3~ a2a3 r')
add('3131 g4f5 . . .',flat_f)
assert len(bars)==111

# 005
# first system
add('224 g4f5 g4e5 g4b4',flat_f)
add('3131 a4c5f5 . . .',ab)
add('224 a4c5f5 a4c5e5 a4c5',four(f'a2 {A} a2 {A}'))
for i in range(107,111): copy(i)
# second
copy(111)
add('242 g4f5 g4e5 g4',four('g2 e3g3d4 e2 e3g3d4'))
add('3131 g4f5 g4e5 g4d5 g4',four('b2 e3g3d4 e2 e3b3d4'))
for i in range(106,110): copy(i)
# third
for i in range(110,117): copy(i)
# fourth
for i in [109,110,111]: copy(i)
copy(120,l=flat_f)
add('2ttt2ttt a4 b4b5 c5c6 dn5dn6 e5e6 e5e6 f5f6 g5g6',
    four('a3c4 b2f3a3 e3g3 e3b3d4'))
add('224 a5a6 r r','242 a3c4 a2 r')
assert len(bars)==138
# The return is engraved in full on 005/006.
for i in range(1,12): copy(i)

# 006, first system
for i in range(12,17): copy(i)
# second
for i in range(17,22): copy(i)
# third
for i in range(22,27): copy(i)
# fourth, compare the dotted figures at 30–31
for i in range(27,30): copy(i)
copy(30)
copy(31)
# fifth and sixth
for i in range(32,41): copy(i)
bars[-1] = ('222 e5e6 b4d5b5 e5g5e6','222 e3 b2b3 e2e3')
assert len(bars)==178

# 006 has F in the bass on the downbeat of this particular restatement.
bars[172] = (bars[172][0], four(f'f3 {E} c3 b3c4en4'))
