# =============================================================================
# re_std [test]                                                   CMakeLists.txt
#
#   Test leaf for the move family, which runs through several of re_std's
# components (utility, algorithm, memory, iterator and type_traits): the
# runner and a unit for each section, all in this directory, in DTest's C++
# face.
# =============================================================================

re_std_add_test(re_std_move_family_tests
    SOURCES move_family_tests_runner.cpp
            move_family_tests_algorithm_move.cpp
            move_family_tests_iter_move.cpp
            move_family_tests_move_backward.cpp
            move_family_tests_move_if_noexcept.cpp
            move_family_tests_move_iterator.cpp
            move_family_tests_traits.cpp
            move_family_tests_uninitialized_move.cpp
            move_family_tests_uninitialized_move_n.cpp
            move_family_tests_utility_move.cpp)
