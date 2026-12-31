#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's <utility>, header-only, in DTest's C face, at every level
# from C++98 on: the umbrella by itself, as re_std_utility_tests_cxx<level>, and
# pair in full, as re_std_pair_tests_cxx<level>. MSVC has no mode below C++14.
#
# path:      /tests/cpp/utility/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.25
#                                                            revised: 2026.12.26
#*******************************************************************************

re_std_add_test(re_std_utility_tests
    SOURCES utility_tests.cpp
    LEVELS  98 11 14 17 20 23)

re_std_add_test(re_std_pair_tests
    SOURCES pair_tests.cpp
    LEVELS  98 11 14 17 20 23)
