# =============================================================================
# re_std  -  cmake/re_std_test.cmake
#
#   re_std_add_test: how every leaf under tests/ asks for its programs.
#
#     re_std_add_test(<name>
#         SOURCES    <file>...
#         [LEVELS    <C++ level>...]
#         [DEFINES   <NAME=value>...]
#         [LIBRARIES <target>...])
#
#   A program is built for each level, <name>_cxx<level>, at that level and
# no other, without extensions, and is a test of CTest's by that name. MSVC has
# no mode below C++14, so there 98 and 11 are left out. Without LEVELS there is
# one program, <name>, at C++20. Each links DTest and this re_std.
# =============================================================================

# _re_std_add_program: one program of a leaf's, at one level
function(_re_std_add_program _target _level)

    cmake_parse_arguments(_arg "" "" "SOURCES;DEFINES;LIBRARIES" ${ARGN})

    add_executable(${_target} ${_arg_SOURCES})
    set_target_properties(${_target} PROPERTIES
        C_STANDARD            17
        C_EXTENSIONS          OFF
        CXX_STANDARD          ${_level}
        CXX_STANDARD_REQUIRED ON
        CXX_EXTENSIONS        OFF)
    target_link_libraries(${_target} PRIVATE
        re_std::re_std djinterp_c_test ${_arg_LIBRARIES})
    target_compile_definitions(${_target} PRIVATE
        "D_TEST_OUTPUT_DIR=\"$<TARGET_FILE_DIR:${_target}>\""
        ${_arg_DEFINES})

    # djinterp's headers, which DTest's are among, use long long in C++98
    # unless they are told that the build is strict
    if (_level EQUAL 98)
        target_compile_definitions(${_target} PRIVATE
            $<$<COMPILE_LANGUAGE:CXX>:D_CFG_ENV_ISO_STRICT=1>)
    endif()

    if (MSVC)
        # without /Zc:__cplusplus cl calls every level C++98
        target_compile_options(${_target} PRIVATE
            /W3 /sdl /permissive- /Zc:preprocessor
            $<$<COMPILE_LANGUAGE:CXX>:/Zc:__cplusplus>)
        # a test that fails in the C runtime writes and ends, rather than
        # showing a dialog that holds the run
        target_sources(${_target} PRIVATE
            "${DJINTERP_TESTS_ROOT}/djinterp/msvc_no_dialog.cpp")
    else()
        # a suite's table of tests names the members it sets, not every one
        target_compile_options(${_target} PRIVATE
            -Wall -Wextra -Wno-missing-field-initializers)
    endif()

    add_test(NAME              ${_target}
             COMMAND           ${_target}
             WORKING_DIRECTORY "$<TARGET_FILE_DIR:${_target}>")

endfunction()

function(re_std_add_test _name)

    cmake_parse_arguments(_arg "" "" "SOURCES;LEVELS;DEFINES;LIBRARIES"
                          ${ARGN})

    if (NOT _arg_SOURCES)
        message(FATAL_ERROR "re_std_add_test(${_name}): SOURCES is required")
    endif()

    set(_rest SOURCES   ${_arg_SOURCES}
              DEFINES   ${_arg_DEFINES}
              LIBRARIES ${_arg_LIBRARIES})

    if (NOT _arg_LEVELS)
        _re_std_add_program(${_name} 20 ${_rest})
        return()
    endif()

    if (MSVC)
        list(REMOVE_ITEM _arg_LEVELS 98 11)
    endif()
    foreach(_level IN LISTS _arg_LEVELS)
        _re_std_add_program(${_name}_cxx${_level} ${_level} ${_rest})
    endforeach()

endfunction()
