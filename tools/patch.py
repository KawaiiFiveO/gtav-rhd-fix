"""Adds the RHD layout in a80-layout.meta to a base vehiclelayouts.meta, in place.

usage: patch.py <vehiclelayouts.meta> [--name <vanilla layout name>]

The layout replaces the vanilla layout of the given name, LAYOUT_STD_STRATUM by default. Seat, seat
anim, entry point, and entry point anim items are added to the base file's sections of the same
name. Line endings are CRLF, as in the base file.
"""
import argparse
import os
import re
import sys

SECTIONS = ('VehicleSeatInfos', 'VehicleSeatAnimInfos', 'VehicleEntryPointInfos', 'VehicleEntryPointAnimInfos')
LAYOUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'a80-layout.meta')


def block(text, start_pat):
    """Span of the <Item> block opened by start_pat, through the line of its </Item>; None if absent."""
    m = re.search(start_pat, text)
    if not m:
        return None
    s = text.rfind('\n', 0, m.start()) + 1
    indent = re.match(r'[ \t]*', text[s:]).group(0)
    e = re.compile(r'^' + re.escape(indent) + r'</Item>[^\n]*\n', re.M).search(text, m.end())
    return s, e.end()


def to_crlf(t):
    return t.replace('\n', '\r\n')


parser = argparse.ArgumentParser(description='Adds the RHD layout to a base vehiclelayouts.meta, in place.')
parser.add_argument('path', help='vehiclelayouts.meta exported from update.rpf')
parser.add_argument('--name', default='LAYOUT_STD_STRATUM', help='vanilla layout to replace')
args = parser.parse_args()

van = open(args.path, 'rb').read().decode('utf-8')
car = open(LAYOUT_PATH, 'rb').read().decode('utf-8').replace('\r\n', '\n')

if 'A80_ENTRY_POINT_DRIVER' in van:
    sys.exit(f'{args.path} is already patched')
target = block(van, r'<Item type="CVehicleLayoutInfo">\s*<Name>' + re.escape(args.name) + '</Name>')
if not target:
    sys.exit(f'{args.name} not found in {args.path}')

ls, le = block(car, r'<Item type="CVehicleLayoutInfo">\s*<Name>')
layout = re.sub(r'<Name>[^<]+</Name>', f'<Name>{args.name}</Name>', car[ls:le], count=1)
out = van[:target[0]] + to_crlf(layout) + van[target[1]:]

for section in SECTIONS:
    m = re.search(rf'<{section}>\n(.*?)^[ \t]*</{section}>', car, re.S | re.M)
    if not m:
        continue
    assert out.count(f'</{section}>') == 1, section
    i = out.rfind('\n', 0, out.index(f'</{section}>')) + 1
    out = out[:i] + to_crlf(m.group(1)) + out[i:]

assert out.count(f'<Name>{args.name}</Name>') == 1
open(args.path, 'wb').write(out.encode('utf-8'))
print(f'Patched {args.path}: {args.name} is the RHD layout')
