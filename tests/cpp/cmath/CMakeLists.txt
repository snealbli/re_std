#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's <cmath>, header-only: the standalone program of
# tests/unintegrated, where it stands, which holds the arithmetic a constant
# expression uses to the C library's. C++98 has no constant expression, C++14
# the first, as re_std_cmath_tests_cxx<level>.
#
# path:      /tests/cpp/cmath/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.23
#                                                            revised: 2026.12.23
#*******************************************************************************

re_std_add_test(re_std_cmath_tests
    SOURCES ../../unintegrated/cpp/cmath/cmath_tests.cpp
    LEVELS  98 14 20 23)
