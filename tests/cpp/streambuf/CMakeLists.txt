#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std::basic_streambuf, header-only, in DTest's C face, built
# once at each level the header has code for, C++11 to C++23, as
# re_std_streambuf_tests_cxx<level>. MSVC has no mode below C++14.
#
# path:      /tests/cpp/streambuf/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.22
#                                                            revised: 2026.12.22
#*******************************************************************************

re_std_add_test(re_std_streambuf_tests
    SOURCES streambuf_tests.cpp
    LEVELS  11 14 17 20 23)
