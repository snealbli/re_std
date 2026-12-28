# =============================================================================
# re_std [test]                                                   CMakeLists.txt
#
#   Test leaf for re_std's algorithms, swaps and comparisons, header-only, in
# DTest's C face, so that it runs below C++17: the runner in this directory and
# the section units from the tests tree, built once at each level re_std has
# code for, C++98 to C++23, as re_std_algorithm_tests_cxx<level>. A header that
# only one level compiles is only tested by a program of that level. MSVC has no
# mode below C++14.
#
# author(s): Samuel 'teer' Neal-Blim                            date: 2026.12.22
# =============================================================================

re_std_add_test(re_std_algorithm_tests
    SOURCES algorithm_tests_runner.cpp
            algorithm_tests_compare.cpp
            algorithm_tests_effort.cpp
            algorithm_tests_modify.cpp
            algorithm_tests_order.cpp
            algorithm_tests_search.cpp
            algorithm_tests_swap.cpp
    LEVELS  98 11 14 17 20 23)

re_std_add_test(re_std_ranges_algorithm_look_tests
    SOURCES ranges_algorithm_tests_look.cpp
    LEVELS  11 14 17 20 23)

re_std_add_test(re_std_ranges_algorithm_write_tests
    SOURCES ranges_algorithm_tests_write.cpp
    LEVELS  11 14 17 20 23)

re_std_add_test(re_std_ranges_algorithm_order_tests
    SOURCES ranges_algorithm_tests_order.cpp
    LEVELS  11 14 17 20 23)

re_std_add_test(re_std_ranges_algorithm_std_tests
    SOURCES ranges_algorithm_tests_std.cpp
    LEVELS  20 23)
