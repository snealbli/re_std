#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's <forward_list>, header-only, in DTest's C face, at
# every level from C++98 on, as re_std_forward_list_tests_cxx<level>. MSVC has
# no mode below C++14.
#
# path:      /tests/cpp/forward_list/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.25
#                                                            revised: 2026.12.25
#*******************************************************************************

re_std_add_test(re_std_forward_list_tests
    SOURCES forward_list_tests.cpp
    LEVELS  98 11 14 17 20 23)
