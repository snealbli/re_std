#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's <chrono>, header-only, in DTest's C face, at every level
# from C++11 on, as
# re_std_chrono_tests_cxx<level>, and for its time zones, as
# re_std_time_zones_tests_cxx<level>.
#
# path:      /tests/cpp/chrono/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.24
#                                                            revised: 2026.12.24
#*******************************************************************************

re_std_add_test(re_std_chrono_tests
    SOURCES chrono_tests.cpp
    LEVELS  11 14 17 20 23)

re_std_add_test(re_std_time_zones_tests
    SOURCES time_zones_tests.cpp
    LEVELS  11 14 17 20 23)
