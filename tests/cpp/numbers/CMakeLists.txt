#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's numbers (numeric, bit, chrono, ratio, limits, span),
# header-only, in DTest's C face, against std's at the levels that have them
# all, as re_std_numbers_tests_cxx<level>.
#
# path:      /tests/cpp/numbers/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.22
#                                                            revised: 2026.12.22
#*******************************************************************************

re_std_add_test(re_std_numbers_tests
    SOURCES numbers_tests.cpp
    LEVELS  20 23)
