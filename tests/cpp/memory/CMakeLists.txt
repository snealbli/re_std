#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's smart pointers, header-only, in DTest's C face, against
# std's, as re_std_memory_tests_cxx<level>; and for ranges' algorithms of raw
# memory, as re_std_ranges_memory_tests_cxx<level>.
#
# path:      /tests/cpp/memory/CMakeLists.txt
# link(s):   TBA
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.22
#                                                            revised: 2026.12.27
#*******************************************************************************

re_std_add_test(re_std_memory_tests
    SOURCES memory_tests.cpp
    LEVELS  20 23)

re_std_add_test(re_std_ranges_memory_tests
    SOURCES ranges_memory_tests.cpp
    LEVELS  11 14 17 20 23)
