#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std::basic_string_view, header-only, in DTest's C face,
# against std's at the levels that have it, as
# re_std_string_view_tests_cxx<level>.
#
# path:      /tests/cpp/string_view/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.22
#                                                            revised: 2026.12.22
#*******************************************************************************

re_std_add_test(re_std_string_view_tests
    SOURCES string_view_tests.cpp
    LEVELS  17 20 23)
