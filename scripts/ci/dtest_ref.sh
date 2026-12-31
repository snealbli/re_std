#!/usr/bin/env bash
#*******************************************************************************
# re_std [ci]                                                       dtest_ref.sh
#
# The tag, branch or commit of djinterp that CI takes DTest from, printed alone:
# the one cmake/dtest.cmake names. Where that is a release that djinterp has
# not tagged yet, it is window/<number>, the branch the release is cut from:
# the two are released on one day, and re_std's tests come first.
#
#   usage:   bash scripts/ci/dtest_ref.sh
#   exit:    0 with the name printed; 1 when dtest.cmake names none
#
# path:      /scripts/ci/dtest_ref.sh
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.28
#                                                            revised: 2026.12.28
#*******************************************************************************
set -uo pipefail

root="$(cd "$(dirname "$0")/../.." && pwd)"
url=https://github.com/djinterp/djinterp.git
ref="$(sed -n 's/^set(RE_STD_DJINTERP_REF "\([^"]*\)".*/\1/p' \
           "$root/cmake/dtest.cmake")"
if [ -z "$ref" ]; then
    echo "dtest_ref: cmake/dtest.cmake names no djinterp" >&2
    exit 1
fi

if [[ "$ref" =~ ^v[0-9] ]] &&
   ! git ls-remote --exit-code --tags "$url" "$ref" > /dev/null &&
   git ls-remote --exit-code --heads "$url" "window/${ref#v}" > /dev/null; then
    ref="window/${ref#v}"
fi
echo "$ref"
