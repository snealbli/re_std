#!/usr/bin/env python3
#*******************************************************************************
# re_std [ci]                                                      tree_rules.py
#
# What the checks beside this file have to know of the tree they check and of
# no other: its name, its folders and its version's header; how a file's place
# gives its banner's tag and its include guard; for the ladder, its units and
# their groups, the folders a compile looks in, and the knobs of its strict
# rung; and what one program cannot hold beside the rest.
#   check_style.py, blank_lines.py, bool_operators.py, toc_symbols.py,
# ladder.py, check_one_program.py, check_hyphens.py, check_lane_names.py,
# check_version.py and check_file_kinds.py load it from their own folder, and
# know nothing of the tree themselves. They are djinterp's, byte for byte: a
# rule of the guides, which are djinterp's too, is changed in one of the two
# repositories and copied, and both stay under one style. This file is
# re_std's own.
#
#
# path:      /scripts/ci/tree_rules.py
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.28
#                                                            revised: 2026.12.28
#*******************************************************************************
import os
import re

# =============================================================================
# 1.  THE TREE
# =============================================================================

# the first word of a banner's title, and of what a check calls its lists
NAME = 're_std'
# the folders a whole run of the style reads: every one that holds C or C++
ROOTS = ('include', 'src', 'tests')
# the library's headers, which owe a user more than a test's header does
HEADERS = 'include'
# where the rules on empty lines, operators and contents lists hold
CODE = ('include', 'src', 'tests')
# the tests, each beside its runner
TESTS = ('tests/',)
# the framework's roots, whose includes say so: djinterp's, which the tests
# include with DTest, and no header of re_std's does
ROOT_HEADERS = ('djinterp.h', 'djinterp.hpp')
# the pair a header's variadic macros stand between; no header has one yet, and
# the first that does defines the pair
QUIET = ('RE_STD_VARIADIC_QUIET_BEGIN', 'RE_STD_VARIADIC_QUIET_END')
# an options type's name, and a knob's, as the guides have the tree name them
OPTIONS_TYPE = r'\w*_options'
KNOB = r'\bRE_STD_CFG_\w+'
EXTENSIONS = ('.h', '.hpp', '.c', '.cpp', '.inl', '.tpp')
# the header that states the version, and what its macros' names begin with
VERSION = ('include/re_std/version.h', 'RE_STD_VERSION')
# folders whose every file is a test's data: none
DATA_ROOTS = ()


def is_umbrella(path):
    """Whether a path is an umbrella header, which has no extension: it
    stands for one of std's headers, whose name it has."""
    return (path.startswith('include/re_std/') and
            not os.path.splitext(path)[1])


def is_code(path):
    """Whether a path is a file the style is checked in."""
    return path.endswith(EXTENSIONS) or is_umbrella(path)


def is_header(path):
    """Whether a path is a header."""
    return path.endswith(('.h', '.hpp')) or is_umbrella(path)


# =============================================================================
# 2.  BANNERS AND GUARDS
# =============================================================================

# A tag: [<component>], the first folder under c/ or cpp/, which is one of
# std's headers', in every root; a file directly in a language folder, or in
# include/re_std itself, [core].
#   A guard: RE_STD_, C_ for the C tree and nothing for the C++ tree, then its
# path with the extension; a run of words that repeats is merged, as in
# djinterp's (ruling #71): cpp/cstdint/cstdint.hpp has RE_STD_CSTDINT_HPP, the
# umbrella cpp/cstdint/cstdint RE_STD_CSTDINT, and c/cstdint/dstdint.h
# RE_STD_C_CSTDINT_DSTDINT_H.


def path_guard(path):
    """The include guard a header's path derives with every segment kept, or
    None where the path is outside the trees the guides cover."""
    parts = path.split('/')
    if parts[:2] != ['include', 're_std']:
        return None
    folders = parts[2:-1]
    out = ['RE_STD']
    if folders and folders[0] in ('c', 'cpp'):
        if folders[0] == 'c':
            out.append('C')
        folders = folders[1:]
    guard = '_'.join(out + folders + [parts[-1]])
    return re.sub(r'[^A-Za-z0-9]+', '_', guard).upper()


def derive_tag(tree, path):
    """The banner tag a file's path derives, or None where the path is
    outside the folders the rule covers."""
    folders = path.split('/')[:-1]
    if not is_code(path) or folders[:1] not in (['include'], ['src'],
                                                ['tests']):
        return None
    folders = folders[1:]
    # re_std's own folder under include/, and the tests no build has yet
    if folders[:1] in (['re_std'], ['unintegrated']):
        folders = folders[1:]
    if folders[:1] in (['c'], ['cpp']):
        folders = folders[1:]
    return '[%s]' % folders[0] if folders else '[core]'


# =============================================================================
# 3.  THE LADDER
# =============================================================================

# the groups of units, all of them run unless a run names some
GROUPS = ('core', 'c', 'cpp')
# each unit is compiled plain and as a test build compiles it
MODES = ('plain', 'testing')
TESTING = ['-DRE_STD_CFG_TESTING=1']
# the knob that holds C++98 to the standard, for the strict rung
STRICT = ['-DRE_STD_CFG_ISO_STRICT=1']
# files that no unit is made of: none
NO_UNITS = re.compile(r'(?!)')


def include_folders(tree):
    """The folders a unit's compile looks in."""
    return [os.path.join(tree, 'include')]


def units(tree, walk, groups):
    """Every unit of the groups named, as (group, language, path); a C
    header comes twice. walk(folder, extensions) gives a folder's files, an
    extension of '' those that have none."""
    out = []

    if 'core' in groups:
        for path in walk('include/re_std', ('.h', '.hpp')):
            if path.count('/') == 2:
                if path.endswith('.h'):
                    out.append(('core', 'c', path))
                out.append(('core', 'cpp', path))
    if 'c' in groups:
        for path in (walk('include/re_std/c', ('.h',)) +
                     walk('src/c', ('.c', '.h'))):
            out.append(('c', 'c', path))
            if path.startswith('include/'):
                out.append(('c', 'cpp', path))
    if 'cpp' in groups:
        for path in (walk('include/re_std/cpp', ('.hpp', '')) +
                     walk('src/cpp', ('.cpp', '.hpp'))):
            out.append(('cpp', 'cpp', path))

    return out


def module_of(path):
    """The component a unit belongs to, for the ladder's summary."""
    parts = path.split('/')
    if parts[0] == 'include':
        parts = parts[1:]
    return '/'.join(parts[1:3]) if len(parts) > 3 else '(core)'


# =============================================================================
# 4.  ONE PROGRAM
# =============================================================================

# the libraries under the headers' folder that one program holds together
LIBRARIES = ('re_std',)
# what is not meant to be there with the rest: nothing
NOT_TOGETHER = ()
