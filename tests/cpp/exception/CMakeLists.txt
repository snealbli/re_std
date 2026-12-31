#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's throw_with_nested and rethrow_if_nested, header-only, in
# DTest's C face, at every level from C++11 on, as
# re_std_nested_exception_tests_cxx<level>. MSVC has no mode below C++14.
#
# path:      /tests/cpp/exception/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.26
#                                                            revised: 2026.12.26
#*******************************************************************************

re_std_add_test(re_std_nested_exception_tests
    SOURCES nested_exception_tests.cpp
    LEVELS  11 14 17 20 23)
