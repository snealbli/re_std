#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's <format>, header-only, in DTest's C face, at every level
# from C++11 on, and against std's where the library has one, as
# re_std_format_tests_cxx<level>.
#
# path:      /tests/cpp/format/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.23
#                                                            revised: 2026.12.23
#*******************************************************************************

re_std_add_test(re_std_format_tests
    SOURCES format_tests.cpp
    LEVELS  11 14 17 20 23)
