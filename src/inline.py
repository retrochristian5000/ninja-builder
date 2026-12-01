# SPDX-License-Identifier: Apache-2.0
import pathlib
import sys


def main():
    name, source, output = sys.argv[1:]
    data = pathlib.Path(source).read_bytes()
    lines = ['const char %s[] =' % name, '""']
    for offset in range(0, len(data), 32):
        lines.append('"' + ''.join('\\x%02x' % b for b in data[offset:offset + 32]) + '"')
    lines.append(';')
    pathlib.Path(output).write_bytes(('\n'.join(lines) + '\n').encode('ascii'))


if __name__ == '__main__':
    main()
