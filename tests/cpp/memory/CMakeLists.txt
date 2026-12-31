#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's smart pointers, header-only, in DTest's C face, against
# std's, as re_std_memory_tests_cxx<level>.
#
# path:      /tests/cpp/memory/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.22
#                                                            revised: 2026.12.22
#*******************************************************************************

re_std_add_test(re_std_memory_tests
    SOURCES memory_tests.cpp
    LEVELS  20 23)
