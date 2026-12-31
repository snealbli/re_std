#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for re_std's <memory_resource>, header-only, in DTest's C face, at
# every level from C++98 on, as re_std_memory_resource_tests_cxx<level>. MSVC
# has no mode below C++14. The suite has threads from C++11 on.
#
# path:      /tests/cpp/memory_resource/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.26
#                                                            revised: 2026.12.26
#*******************************************************************************

set(THREADS_PREFER_PTHREAD_FLAG ON)
find_package(Threads REQUIRED)

re_std_add_test(re_std_memory_resource_tests
    SOURCES   memory_resource_tests.cpp
    LIBRARIES Threads::Threads
    LEVELS    98 11 14 17 20 23)
