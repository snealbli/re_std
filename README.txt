re_std
======

The C++ standard library again, in headers alone, for C++98 to C++26: what a
later standard brought is there at every earlier level that can hold it. For
C99 and later it has the fixed-width integers. It includes the compiler's own
headers and nothing else.

    #include <re_std/cpp/expected/expected.hpp>  // one facility
    #include <re_std/cpp/span/span>              // all of std's <span>

    re_std::expected<int, long> parsed = 5;

Taking it
---------
Put include/ on the include path. Or, with CMake, take the package, installed
or fetched at a release's tag from https://github.com/djinterp/re_std.git; the
target is the same either way:

    find_package(re_std 0.9 REQUIRED)
    target_link_libraries(program PRIVATE re_std::re_std)

Testing it
----------
    cmake -S . -B out
    cmake --build out
    ctest --test-dir out --output-on-failure

The tests run on DTest, which is djinterp's, so that build fetches djinterp.
Nothing else here needs it.

Reading on
----------
    docs/README.html                 what it has, and what to know before
                                     writing against it
    docs/re_std_modules.html         every module, and the levels it works at
    docs/re_std_compatibility.html   every facility, beside std's

Licence
-------
MIT: LICENSE. Three headers hold others' work too, whose notices go with them:
    docs/freebsd_catrig_license.txt  complex/kernel_hyperbolic.hpp
    docs/unicode_license_v3.txt      chrono/windows_zones.hpp and
                                     format/format_characters.hpp

re_std was a part of djinterp, https://github.com/djinterp/djinterp, up to
0.9.0. The two are released together, with one version, up to 1.0.0.
