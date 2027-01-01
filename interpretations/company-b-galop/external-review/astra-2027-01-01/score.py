"""Manual reading. Each row is a printed bar. See README for notation and variants."""
# Pitch letters take the current signature unless n (natural) or b (flat)
# follows. Octaves here are staff positions, before any 8va line.
# Space separates attacks, adjoining pitches sound together. ~ ties forward.
# | separates simultaneous voices. R = rest, X = invisible alignment rest.
# h half, q quarter, e eighth, d dotted eighth, s sixteenth, t triplet eighth.
rows = {}

def bar(n, upper, lower, rh='eeee', lh='eeee'):
    assert n not in rows
    rows[n] = [(upper, rh), (lower, lh)]

def octs(notes):
    return ' '.join(p + p[:-1] + str(int(p[-1])+1) for p in notes.split())

def four(p):
    return ' '.join([p]*4)

# 002, printed p.3, system 1
for n, bass in enumerate([
        'R','B3D4F4A4','B3E4G4','A3B3D4F4~','A3B3D4F4',
        'B3E4G4','A3B3D4F4','G3B3E4~','G3B3E4','A3B3D4F4',
        'G3B3E4','F3A3B3D4~','F3A3B3D4'], 1):
    bar(n,'B4~',bass,'h','h')
bar(14,'B4 R B4','R','qee','h')

# Vivace, system 2
a = 'E2E3 G3B3E4 G2G3 G3B3E4'
b = 'E2E3 G3B3E4 B1B2 G3B3E4'
bar(15,four('G4E5'),a,'dsee')
bar(16,'G4E5 R B4',b,'qee')
bar(17,four('A4A5'),'C3C4 E3A3C4 A2A3 E3A3C4','dsee')
bar(18,'G4G5 R B4',a,'qee')
bar(19,'A4F5 A4C5 A4C5 A4D5','B2B3 F3B3D4 F2F3 F3A3B3','dsee')
bar(20,'A4C5 G4B4 G4E5','D2D3 F3B3D4 E2E3 G3B3E4','qds')

# System 3
bar(21,'G4E5 G4E5 A4D5 A4E5','B2B3 G3B3E4 F2F3 F3A3B3')
bar(22,'A4F5 R B4',octs('B2 A2 G2 F2'),'qee')
bar(23,four('G4E5'),'E2E3 G3B3E4 B2B3 G3B3E4','dsee')
bar(24,'G4E5 R B4',a,'qee')
bar(25,four('A4A5'),'A2A3 E3A3C4 E2E3 E3A3C4','dsee')
bar(26,'G4G5 R B4','E2E3 G2G3 B2B3 G3B3E4','qee')

# System 4, common bar and two three-bar voltas
bar(27,octs('B4 B4 An4 B4'),'A2A3 G3B3E4 G2G3 G3B3E4','dsee')
for n in (28,31):
    bar(n,octs('D5 C5 B4 A4'),'F2F3 A3B3D4 D2D3 A3B3D4')
bar(29,octs('G4 F4 C4 D4'),'B1B2 F3A3B3D4 C2C3 F3A3B3D4')
bar(30,'E4E5 E4E5 E4E5 R','E2E3 E3G3B3 E2E3 R')
bar(32,octs('B3 B3 C4 D4'),'B1B2 F3A3B3 B1B2 F3A3B3')
bar(33,'E4E5 E4E5 E4E5 R','E2E3 G3B3E4 E2E3 R')

# 003, p.4, system 1. Divide the treble staff at independent stems.
c = 'E3 G3B3E4 E3 G3B3E4'
d = 'B2 F3A3B3 B2 F3A3B3'
bar(34,'D5~|R E4',c,'h|qq')
bar(35,'D5|F4 G4',c,'h|qq')
bar(36,'C5~|A4','A2 C3E3A3 C3 E3A3C4','h|h')
bar(37,'C5~|E4','E3 A3C4 A2 C3E3A3','h|h')
bar(38,'C5 B4|Dn4~',d,'qq|h')

# System 2
bar(39,'A4 F4|Dn4',d,'qq|h')
bar(40,'B4|Db4~','G2 B2E3G3 E2 B2E3G3','h|h')
bar(41,'E4|D4','E2E3 E2E3 E2E3 E2E3 E2E3','h|h','essee')
for n, mel in [(42,'E4 F4|C4~'),(43,'G4 A4|C4')]:
    bar(n,mel,'A2 C3E3A3 A2 C3E3A3','qq|h')
bar(44,'C4An4','F2 E3F3An3 C3 E3F3An3','h')

# System 3
bar(45,'Dn4B4','B2 Dn3F3B3 B2 Dn3F3B3','h')
bar(46,'Db4F4','Db3 F3A3D4 D3 F3A3D4','h')
bar(47,'A4 G4|D4~','E2E3 G3B3 B1B2 G3B3','qq|h')
bar(48,'F4 G4|D4','G1G2 G3B3 B1B2 G3B3','qq|h')
bar(49,'C4A4','A1A2 C3E3A3 C2C3 E3A3','h')
bar(50,'C4A4 R',octs('A2 A2 B2 C3'),'qq')

# Systems 4 and 5
for n in (51,52,54,56,58):
    r = 'dsee' if n == 51 else 'eeee'
    bar(n,four('C4A4'),four('A2A3'),r,r)
for n,u,l in [(53,'En5 Eb5','En3 Eb3'),(55,'E5 D5','E3 D3'),(57,'D5 C5','D3 C3')]:
    bar(n,octs(u)+' C4A4',octs(l)+' A2A3','qds','qds')
for n, seq in [(59,'A A An An'),(60,'B B Bn Bn'),(61,'C C D D'),(62,'Dn Dn E E'),
               (63,'E E F F')]:  # 63 is the first bar of 004
    def scale(o):
        return octs(' '.join(x+str(o+int(x[0] in 'CDEF')) for x in seq.split()))
    bar(n,scale(4),scale(2),'dsds','dsds')

# 004, p.5, system 1 after the heavy double bar
bar(64,'A4Gb5 A4E5','A1A2 E3A3C4 C3 E3A3C4','qq')
bar(65,'A4Gb5 A4E5','E2E3 G3A3C4 C3 G3A3C4','qq')
bar(66,'A4F5 A4D5','D2D3 F3A3D4 A2 F3A3D4','qq')
bar(67,'A4F5 A4D5','D2D3 F3A3D4 F3 A3D4F4','qq')

# System 2, 8va continues through 71
bar(68,'An4E5 An4C5','F2F3 An3C4E4 F3 G3B3E4','qq')
bar(69,'Ab4E5 A4C5','F2F3 G3B3D4 F3 G3B3D4','qq')
bar(70,octs('D5 B4'),'R Gn3B3D4E4 R Gn3B3D4E4','qq')
bar(71,octs('C5 A4'),'R Gb3B3D4E4 R G3B3D4E4','qq')
# Two-note tremolos; each notated half has one quarter of metric time.
for n,mel in [(72,'A4 B4'),(73,'C5 D5'),(74,'Dn5 E5'),(75,'En5 F5')]:
    bar(n,octs(mel),'A2 C3E3G3','qq','qq')

# End of system 3, then system 4. Lower staff switches to treble at 78.
bar(76,octs('A4 B4 C5 D5'),octs('A2 B2 C3 D3'))
bar(77,octs('E5 F5 G5 A5'),octs('E3 F3 G3 A3'))
bar(78,octs('B4 A4 B4 C5'),octs('B3 A3 B3 C4'))
bar(79,'D5D6 R','D4D5 R','qq','qq')

# Coda. Triplet groups, alternating hands on the same staff, then across staves.
bar(80,'D5 D5 D6 A4 A4 A5','X','tttttt','h')
bar(81,'F4 F4 F5 D4 D4 D5','X','tttttt','h')
bar(82,'A4 A4 A5 F4 F4 F5','X','tttttt','h')
bar(83,'D4 D4 D5 X X A4','X A3 A3 X','tttttt','qttt')
bar(84,'X X F4 X X D4','F3 F3 X D3 D3 X','tttttt','tttttt')
for n, bass in [(85,'D2 F2'),(86,'A2 D3')]:
    bar(n,' '.join(['D5D6']*6),octs(bass),'tttttt','qq')
bar(87,'D5D6 R X','F3F4 R D3F3A3D4','qee','qee')
bar(88,'X R','F2D3F3A3D4 R','qq','qq')
