#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's <generator>, header-only, in DTest's C face, at the
# levels that have coroutines, as re_std_generator_tests_cxx<level>.
#
# path:      /tests/cpp/generator/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.27
#                                                            revised: 2026.12.27
#*******************************************************************************

re_std_add_test(re_std_generator_tests
    SOURCES generator_tests.cpp
    LEVELS  20 23)
