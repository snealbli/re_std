#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for the functions of re_std's <iterator> and <utility> that give
# way to std's, header-only, in DTest's C face, at every level from C++98 on,
# as re_std_gives_way_tests_cxx<level>. MSVC has no mode below C++14.
#
# path:      /tests/cpp/iterator/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.25
#                                                            revised: 2026.12.25
#*******************************************************************************

re_std_add_test(re_std_gives_way_tests
    SOURCES gives_way_tests.cpp
    LEVELS  98 11 14 17 20 23)
