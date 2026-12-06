"""Compute comparison hashes for the four Meson qualification products."""
from hashlib import sha256
from pathlib import Path
import re
import sys

product_root = Path(sys.argv[1])
products = sys.argv[2:]
prefix = 'examples/hello/hello_compdb'
log = (product_root / f'{prefix}.meson.log').read_bytes()
source = re.fullmatch(rb'Source dir: (/.+)/examples/hello', log.splitlines()[2])
build = re.fullmatch(rb'Build dir: (/[^ \n]+/meson_configure_[A-Za-z0-9_]+)', log.splitlines()[3])
if not source or not build or source[1] == build[1]:
    raise SystemExit('Meson did not report the expected fixture directories')

for name in products:
    data = (product_root / name).read_bytes()
    if name in (f'{prefix}.introspect.json', f'{prefix}.meson.log'):
        data = data.replace(source[1] + b'/', b'<EXECROOT>/')
        data = re.sub(re.escape(build[1]) + rb'(?=[/\x22\x27\s]|$)', b'<BUILD>', data)
    print(f'{sha256(data).hexdigest()}  {name}')
