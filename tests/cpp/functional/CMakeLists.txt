# =============================================================================
# re_std [test]                                                   CMakeLists.txt
#
#   Test leaf for re_std/cpp/functional/function.hpp, in DTest's C face: the
# runner and the section's unit.
#
# author(s): Samuel 'teer' Neal-Blim                            date: 2026.11.11
# =============================================================================

re_std_add_test(re_std_function_tests
    SOURCES function_tests_runner.cpp
            function_tests_function.cpp)
