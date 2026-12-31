#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's expected, header-only, in DTest's C face, at every level
# as re_std_expected_tests_cxx<level>. MSVC has no mode below C++14.
#
# path:      /tests/cpp/expected/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.26
#                                                            revised: 2026.12.26
#*******************************************************************************

re_std_add_test(re_std_expected_tests
    SOURCES expected_tests.cpp
    LEVELS  98 11 14 17 20 23)
