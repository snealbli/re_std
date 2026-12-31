#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's <vector>, header-only, in DTest's C face, at every level
# from C++98 on, as re_std_vector_tests_cxx<level>. MSVC has no mode below
# C++14.
#
# path:      /tests/cpp/vector/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.24
#                                                            revised: 2026.12.24
#*******************************************************************************

re_std_add_test(re_std_vector_tests
    SOURCES vector_tests.cpp
    LEVELS  98 11 14 17 20 23)
