#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's optional, variant, expected, tuple and pair,
# header-only, in DTest's C face: their rules at each level, C++98 to C++23, as
# re_std_vocabulary_tests_cxx<level>, random scripts against std's at the levels
# that have them, as re_std_vocabulary_std_tests_cxx<level>, and what each says
# that it can do, against std's, as re_std_vocabulary_traits_tests_cxx<level>.
# MSVC has no mode below C++14.
#
# path:      /tests/cpp/vocabulary/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.22
#                                                            revised: 2026.12.25
#*******************************************************************************

re_std_add_test(re_std_vocabulary_tests
    SOURCES vocabulary_tests.cpp
    LEVELS  98 11 14 17 20 23)

re_std_add_test(re_std_vocabulary_std_tests
    SOURCES vocabulary_tests_std.cpp
    LEVELS  17 23)

re_std_add_test(re_std_vocabulary_traits_tests
    SOURCES vocabulary_tests_traits.cpp
    LEVELS  17 20 23)
