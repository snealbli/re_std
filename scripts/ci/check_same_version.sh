#!/usr/bin/env bash
#*******************************************************************************
# re_std [ci]                                              check_same_version.sh
#
# Up to 1.0.0 re_std has djinterp's version, number and label, so that one
# number names what goes together (ruled 2026.12.28). This reads djinterp's
# from its repository and holds include/re_std/version.h to it. Past 1.0.0 the
# two go their own ways, and it has nothing to say.
#   It asks the branches of djinterp's that a commit of this branch may go
# with, and is content when one of them has this version: window/<number>, the
# one that release is cut from; the branch with this one's name, main or
# release/0.9; and for main also next, where what main will be waits for its
# pull request.
#
#   usage:   bash scripts/ci/check_same_version.sh [BRANCH]
#            BRANCH   this repository's branch, or the one a pull request goes
#                     to (default: main)
#   exit:    0 when the two agree, or need not; 1 when they differ; 2 when
#            either version cannot be read
#
# path:      /scripts/ci/check_same_version.sh
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.28
#                                                            revised: 2026.12.28
#*******************************************************************************
set -uo pipefail

root="$(cd "$(dirname "$0")/../.." && pwd)"
branch="${1:-main}"
git_url=https://github.com/djinterp/djinterp.git
raw_url=https://raw.githubusercontent.com/djinterp/djinterp

# version_of <prefix>
#   the version string a version header on stdin states: the value of
# <prefix>_VERSION_STRING.
version_of() {
    sed -n "s/^ *# *define  *$1_VERSION_STRING  *\"\([^\"]*\)\".*/\1/p" |
        head -n 1
}

mine="$(version_of RE_STD < "$root/include/re_std/version.h")"
if [ -z "$mine" ]; then
    echo "check_same_version: include/re_std/version.h states no version" >&2
    exit 2
fi

number="${mine%%-*}"
newest="$(printf '%s\n' "$number" 1.0.0 | sort -V | tail -n 1)"
if [ "$newest" != 1.0.0 ]; then
    echo "check_same_version: $mine is past 1.0.0, and may differ"
    exit 0
fi

asked=("window/$number" "$branch")
if [ "$branch" != main ]; then
    asked+=(main)
else
    asked+=(next)
fi
seen=()
for from in "${asked[@]}"; do
    git ls-remote --exit-code --heads "$git_url" "refs/heads/$from" \
        > /dev/null || continue
    theirs="$(curl -fsSL "$raw_url/$from/djinterp/inc/djinterp/c/dversion.h" |
              version_of D)"
    if [ "$mine" = "$theirs" ]; then
        echo "check_same_version: $mine, as djinterp's $from"
        exit 0
    fi
    [ -n "$theirs" ] && seen+=("$theirs on $from")
done
if [ ${#seen[@]} -eq 0 ]; then
    echo "check_same_version: no version read from djinterp" >&2
    exit 2
fi

list="$(printf '%s, ' "${seen[@]}")"
echo "FAIL re_std is $mine and djinterp is ${list%, }: up to 1.0.0 they are" \
     "released together, with one version"
exit 1
