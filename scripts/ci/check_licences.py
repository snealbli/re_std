#!/usr/bin/env python3
#*******************************************************************************
# re_std [ci]                                                  check_licences.py
#
# Each of re_std's files says what licence it is under, in one line of its
# banner that a licence scanner reads, below link(s): (ruled 2026.12.28):
#         * SPDX-License-Identifier: MIT
#   re_std is under the MIT licence, LICENSE. A header that holds another's work
# too names both, and that work's own notice goes with it, in docs/ (OTHERS).
#   The checks that are djinterp's byte for byte, in both repositories, have no
# such line, since djinterp's banners have none (SHARED).
#
#   usage:   python3 scripts/ci/check_licences.py [--tree DIR]
#   options: --tree DIR   the tree (default: the one this script is in)
#   exit:    0 when every banner names its licence and every notice is there; 1
#            when one does not or is not; 2 when git could not list the files
#
#
# path:      /scripts/ci/check_licences.py
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.30
#                                                            revised: 2026.12.30
#*******************************************************************************
import argparse
import os
import re
import subprocess
import sys

LICENCE = 'MIT'

# the headers that hold another's work: what they are under, and the notice
# that goes with them, which each names
OTHERS = {
    # Unicode's data
    'include/re_std/cpp/chrono/windows_zones.hpp':
        ('MIT AND Unicode-3.0', 'docs/unicode_license_v3.txt'),
    'include/re_std/cpp/format/format_characters.hpp':
        ('MIT AND Unicode-3.0', 'docs/unicode_license_v3.txt'),
    # the inverse functions, which follow FreeBSD's catrig.c
    'include/re_std/cpp/complex/kernel_hyperbolic.hpp':
        ('MIT AND BSD-2-Clause', 'docs/freebsd_catrig_license.txt'),
}

# djinterp's, byte for byte
SHARED = {'scripts/ci/' + name for name in (
    'blank_lines.py', 'bool_operators.py', 'check_eol.py',
    'check_file_kinds.py', 'check_hyphens.py', 'check_lane_names.py',
    'check_one_program.py', 'check_style.py', 'check_version.py', 'ladder.py',
    'push_base.sh', 'toc_symbols.py')}

# a banner's link(s): line, in C and C++ or in a script
LINK = re.compile(r'^([*#]) link\(s\): ')


def problems_of(path, lines):
    """What is wrong with a file's banner, a line of text for each."""
    out = []
    want = OTHERS.get(path, (LICENCE, None))[0]
    for number, line in enumerate(lines):
        match = LINK.match(line)
        if not match:
            continue
        below = lines[number + 1] if number + 1 < len(lines) else ''
        # a script that writes a header has that header's banner too, whose
        # licence may be another; it has to have one
        first = match.group(1) == '#' or not path.endswith('.py')
        line_of = '%s SPDX-License-Identifier: ' % match.group(1)
        if not below.startswith(line_of):
            out.append('%s:%d: no licence below link(s):' % (path, number + 1))
        elif first and below != line_of + want:
            out.append('%s:%d: the licence is %s, not %s' % (
                path, number + 2, below[len(line_of):], want))

    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tree', default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    tree = parser.parse_args().tree
    listed = subprocess.run(
        ['git', '-C', tree, 'ls-files', '-z', '--cached', '--others',
         '--exclude-standard'], capture_output=True)
    if listed.returncode:
        print('check_licences: git could not list the files', file=sys.stderr)
        return 2

    found = []
    banners = 0
    for path in sorted(listed.stdout.decode('utf-8').split('\0')):
        full = os.path.join(tree, path)
        if not path or path in SHARED or not os.path.isfile(full):
            continue
        with open(full, 'rb') as handle:
            lines = handle.read().decode('utf-8', 'replace').split('\n')
        banners += any(LINK.match(line) for line in lines)
        found += problems_of(path, lines)

    for path, (_, notice) in sorted(OTHERS.items()):
        full = os.path.join(tree, path)
        if not os.path.isfile(full):
            found.append('%s: not in the tree' % path)
            continue
        with open(full, encoding='utf-8') as handle:
            if notice not in handle.read():
                found.append('%s: does not name %s' % (path, notice))
        if not os.path.isfile(os.path.join(tree, notice)):
            found.append('%s: not in the tree' % notice)

    for line in found:
        print(line)
    print('check_licences: %d files with a banner, %d without their licence'
          % (banners, len(found)))

    return 1 if found else 0


if __name__ == '__main__':
    sys.exit(main())
