import sys
filename = "/home/ramadan/code/manual/kv_serialize/kv_serialize.py"
with open(filename, 'r') as f:
    content = f.read()

content = content.replace('data_bytes = b""', 'data_bytes = bytearray()')
content = content.replace('data_bytes += f.read()', 'data_bytes.extend(f.read())')

with open(filename, 'w') as f:
    f.write(content)
