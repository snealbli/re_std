# =============================================================================
# re_std [test]                                                   CMakeLists.txt
#
#   Test leaf for re_std/cpp/numeric, in DTest's C face: the runner and the
# suite's blocks, one a file.
#
# author(s): Samuel 'teer' Neal-Blim                            date: 2026.12.22
# =============================================================================

re_std_add_test(re_std_numeric_tests
    SOURCES numeric_tests_runner.cpp
            restd_numeric_tests_midpoint.cpp)
