#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's <coroutine>, header-only and empty below C++20: the
# standalone program of tests/unintegrated, where it stands, as
# re_std_coroutine_tests_cxx<level>.
#
# path:      /tests/cpp/coroutine/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.23
#                                                            revised: 2026.12.23
#*******************************************************************************

re_std_add_test(re_std_coroutine_tests
    SOURCES ../../unintegrated/cpp/coroutine/coroutine_tests.cpp
    LEVELS  20 23)
