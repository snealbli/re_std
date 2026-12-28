# =============================================================================
# re_std [test]                                                   CMakeLists.txt
#
#   Test leaf for re_std/cpp/any, in DTest's C face: the runner, the suite's
# helpers and its nine blocks, one a file.
#
# author(s): Samuel 'teer' Neal-Blim                            date: 2026.11.23
# =============================================================================

re_std_add_test(re_std_any_tests
    SOURCES any_tests_runner.cpp
            restd_any_tests.cpp
            test_any_cast.cpp
            test_constexpr.cpp
            test_construction.cpp
            test_edge_cases.cpp
            test_make_any.cpp
            test_modifiers.cpp
            test_observers.cpp
            test_retrieval.cpp
            test_std_compat.cpp)
