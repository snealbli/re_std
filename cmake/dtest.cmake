# =============================================================================
# re_std  -  cmake/dtest.cmake
#
#   DTest, which re_std's tests run on. It is djinterp's, and djinterp takes
# re_std as a package; so a build of the tests fetches djinterp, and djinterp
# finds this re_std already there and uses it. Nothing but the tests needs
# djinterp, and of djinterp only what a test program links is built.
#
#   settings:
#     RE_STD_DJINTERP_REF  the tag, branch or commit of djinterp that is
#                          fetched: by default the release below, which is
#                          raised by hand when the tests need a newer DTest.
#                          v0.9.1 is the first that takes re_std as a package
#     FETCHCONTENT_SOURCE_DIR_DJINTERP
#                          a checkout of djinterp to use in place of one
#                          fetched: CMake's own setting
# =============================================================================

set(RE_STD_DJINTERP_REF "v0.9.1" CACHE STRING
    "the tag, branch or commit of djinterp that re_std's tests fetch")

include(FetchContent)
FetchContent_Declare(djinterp
    GIT_REPOSITORY https://github.com/djinterp/djinterp.git
    GIT_TAG        "${RE_STD_DJINTERP_REF}"
    SOURCE_SUBDIR  djinterp/build/cmake/config)

# djinterp's own tests are not built, whatever BUILD_TESTING says here
function(_re_std_fetch_djinterp)
    set(BUILD_TESTING OFF)
    message(STATUS "re_std: DTest from djinterp, ${RE_STD_DJINTERP_REF}")
    FetchContent_MakeAvailable(djinterp)
endfunction()
_re_std_fetch_djinterp()

FetchContent_GetProperties(djinterp SOURCE_DIR _re_std_djinterp_dir)
set_property(DIRECTORY "${_re_std_djinterp_dir}/djinterp/build/cmake/config"
             PROPERTY EXCLUDE_FROM_ALL ON)

if (NOT TARGET djinterp_c_test)
    message(FATAL_ERROR
            "re_std: ${RE_STD_DJINTERP_REF} of djinterp has no DTest library")
endif()
