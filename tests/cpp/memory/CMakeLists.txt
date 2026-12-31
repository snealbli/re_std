#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's smart pointers, header-only, in DTest's C face, against
# std's, as re_std_memory_tests_cxx<level>; for unique_ptr and for shared_ptr by
# themselves, from C++11 on, as re_std_unique_ptr_tests_cxx<level> and
# re_std_shared_ptr_tests_cxx<level>, the latter with threads; for what they can
# be made of, by std's answers, as re_std_smart_pointer_std_tests_cxx<level>; and
# for ranges' algorithms of raw memory, as re_std_ranges_memory_tests_cxx<level>.
#
# path:      /tests/cpp/memory/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.22
#                                                            revised: 2026.12.27
#*******************************************************************************

set(THREADS_PREFER_PTHREAD_FLAG ON)
find_package(Threads REQUIRED)

re_std_add_test(re_std_memory_tests
    SOURCES   memory_tests.cpp
    LIBRARIES Threads::Threads
    LEVELS    20 23)

re_std_add_test(re_std_smart_pointer_std_tests
    SOURCES   smart_pointer_std_tests.cpp
    LIBRARIES Threads::Threads
    LEVELS    20 23)

re_std_add_test(re_std_unique_ptr_tests
    SOURCES   unique_ptr_tests.cpp
    LIBRARIES Threads::Threads
    LEVELS    11 14 17 20 23)

re_std_add_test(re_std_shared_ptr_tests
    SOURCES   shared_ptr_tests.cpp
    LIBRARIES Threads::Threads
    LEVELS    11 14 17 20 23)

re_std_add_test(re_std_ranges_memory_tests
    SOURCES   ranges_memory_tests.cpp
    LIBRARIES Threads::Threads
    LEVELS    11 14 17 20 23)
