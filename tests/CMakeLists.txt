# =============================================================================
# re_std  -  tests/CMakeLists.txt
#
#   re_std's tests: DTest, the function its leaves use, and each folder that
# has a leaf. A leaf says which programs it makes, at which levels.
#     cmake -S . -B out && cmake --build out
#     ctest --test-dir out --output-on-failure
# =============================================================================

include("${PROJECT_SOURCE_DIR}/cmake/dtest.cmake")
include("${PROJECT_SOURCE_DIR}/cmake/re_std_test.cmake")

file(GLOB_RECURSE _leaves CONFIGURE_DEPENDS
     "${CMAKE_CURRENT_SOURCE_DIR}/*/CMakeLists.txt")
list(SORT _leaves)
foreach(_leaf IN LISTS _leaves)
    get_filename_component(_folder "${_leaf}" DIRECTORY)
    file(RELATIVE_PATH _folder "${CMAKE_CURRENT_SOURCE_DIR}" "${_folder}")
    add_subdirectory("${_folder}")
endforeach()
