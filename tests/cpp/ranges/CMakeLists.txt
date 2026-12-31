#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's ranges, header-only, in DTest's C face: against plain
# loops at each level the views have code for, C++11 to C++23, as
# re_std_ranges_tests_cxx<level>, and against std's views at the two levels that
# have them, as re_std_ranges_std_tests_cxx<level>, and one on another, as
# re_std_ranges_std_pairs_tests_cxx<level>. ranges::to has a suite of its own,
# re_std_ranges_to_tests_cxx<level>. MSVC has no mode below C++14.
#
# path:      /tests/cpp/ranges/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.22
#                                                            revised: 2026.12.27
#*******************************************************************************

re_std_add_test(re_std_ranges_tests
    SOURCES ranges_tests.cpp
    LEVELS  11 14 17 20 23)

re_std_add_test(re_std_ranges_to_tests
    SOURCES ranges_tests_to.cpp
    LEVELS  11 14 17 20 23)

re_std_add_test(re_std_ranges_std_tests
    SOURCES ranges_tests_std.cpp
    LEVELS  20 23)

re_std_add_test(re_std_ranges_std_pairs_tests
    SOURCES ranges_tests_std_pairs.cpp
    LEVELS  20 23)
