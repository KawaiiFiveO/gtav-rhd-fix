"""Prints model-space positions of a vehicle model's bones, read from a .yft in an RPF7 archive.

usage: bones.py <dlc.rpf> <path in archive> <bone name ...>

Example path: x64/vehicles.rpf/na1.yft. +x is the car's right; an RHD rig has seat_dside_f and
steeringwheel at +x. Archives must be OPEN or unencrypted.
"""
import struct, sys, zlib, math, re
MAGIC = 0x52504637

def entries(data, base=0, prefix=''):
    magic, count, nlen, enc = struct.unpack_from('<IIII', data, base)
    assert magic == MAGIC
    toc = data[base+16: base+16+count*16]; names = data[base+16+count*16: base+16+count*16+nlen]
    nm = lambda o: names[o:names.index(b'\0', o)].decode()
    ents = []
    for i in range(count):
        w0, w1, w2, w3 = struct.unpack_from('<IIII', toc, i*16)
        if w1 == 0x7FFFFF00: ents.append(('dir', nm(w0), w2, w3)); continue
        q = struct.unpack_from('<Q', toc, i*16)[0]
        ents.append(('res' if q >> 63 else 'bin', nm(q & 0xFFFF), base + ((q >> 40) & 0x7FFFFF)*512, (q >> 16) & 0xFFFFFF, w2, w3))
    out = {}
    def walk(i, path):
        e = ents[i]
        if e[0] == 'dir':
            for j in range(e[2], e[2]+e[3]): walk(j, path + ents[j][1] + ('/' if ents[j][0] == 'dir' else ''))
            return
        full = prefix + path
        if e[0] == 'bin' and e[1].lower().endswith('.rpf'): out.update(entries(data, e[2], full + '/'))
        else: out[full] = e
    walk(0, '')
    return out

def size_from_flags(f):
    s = (((f>>27)&1)<<0)+(((f>>26)&1)<<1)+(((f>>25)&1)<<2)+(((f>>24)&1)<<3)+(((f>>17)&0x7F)<<4)+(((f>>11)&0x3F)<<5)+(((f>>7)&0xF)<<6)+(((f>>5)&3)<<7)+(((f>>4)&1)<<8)
    return (0x200 << (f & 0xF)) * s

def qmul(a, b):
    ax, ay, az, aw = a; bx, by, bz, bw = b
    return (aw*bx+ax*bw+ay*bz-az*by, aw*by-ax*bz+ay*bw+az*bx, aw*bz+ax*by-ay*bx+az*bw, aw*bw-ax*bx-ay*by-az*bz)
def qrot(q, v):
    p = qmul(qmul(q, (v[0], v[1], v[2], 0)), (-q[0], -q[1], -q[2], q[3])); return p[:3]

rpf, path = sys.argv[1], sys.argv[2]
data = open(rpf, 'rb').read()
e = entries(data)[path]
_, _, off, size, sysf, gfxf = e
raw = data[off: off + size]
assert raw[:4] == b'RSC7', raw[:4]
blob = zlib.decompress(raw[16:], -15)
virt = blob[:size_from_flags(sysf)]
want = sys.argv[3:]
found = {}
for name in want:
    for sm in re.finditer(re.escape(name.encode() + b'\0'), virt):
        ptr = struct.pack('<Q', 0x50000000 + sm.start())
        p = virt.find(ptr)
        while p >= 0 and name not in found:
            b = p - 0x38
            if b >= 0:
                sc = struct.unpack_from('<4f', virt, b + 0x20)
                if abs(sc[3] - 1.0) < 1e-3 and all(abs(x - 1) < 0.5 for x in sc[:3]):
                    found[name] = b
            p = virt.find(ptr, p + 1)
def bone(b):
    rot = struct.unpack_from('<4f', virt, b); tr = struct.unpack_from('<3f', virt, b+0x10)
    parent = struct.unpack_from('<h', virt, b+0x32)[0]; idx = struct.unpack_from('<h', virt, b+0x42)[0]
    return rot, tr, parent, idx
for name in want:
    if name not in found: print(f'{name:16s} not found'); continue
    b = found[name]; rot, tr, parent, idx = bone(b)
    base = b - idx*0x50
    q, pos = rot, tr
    while parent >= 0:
        prot, ptr_, pparent, _ = bone(base + parent*0x50)
        pos = tuple(a+c for a, c in zip(qrot(prot, pos), ptr_)); q = qmul(prot, q); parent = pparent
    print(f'{name:16s} x={pos[0]:+.3f} y={pos[1]:+.3f} z={pos[2]:+.3f}')
