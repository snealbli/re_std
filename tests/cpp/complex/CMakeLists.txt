#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's <complex>, header-only: the standalone program of
# tests/unintegrated, where it stands, which holds it to std's, as
# re_std_complex_tests_cxx<level>.
#
# path:      /tests/cpp/complex/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.23
#                                                            revised: 2026.12.23
#*******************************************************************************

re_std_add_test(re_std_complex_tests
    SOURCES ../../unintegrated/cpp/complex/complex_tests.cpp
    LEVELS  98 14 20 23)
