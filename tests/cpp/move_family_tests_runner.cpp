/*******************************************************************************
* re_std [core]                                     move_family_tests_runner.cpp
*
*   Entry point for the move family's suite. Defines DTEST_SPEC_MODE so that the
* suite header compiles its move_family_spec() provider, builds the default
* option set, requests a PDF report, and hands the module spec to run_module.
* The section translation units supply the predicate bodies the spec's entries
* reference.
*
*
* requires:  C++20
* path:      /tests/cpp/move_family_tests_runner.cpp
* link(s):   TBA
* SPDX-License-Identifier: MIT
* author(s): Samuel 'teer' Neal-Blim                         created: 2026.07.10
*                                                            revised: 2026.12.28
*******************************************************************************/
#define DTEST_SPEC_MODE

#include <string>

#include "move_family_tests.hpp"


int main()
{
    namespace dt = ::djinterp::test;
    namespace tt = ::djinterp::testing;

    dt::DTestOptionSet opts = dt::default_test_options();
    opts.set<dt::DTestOption::document>(dt::test_doc_type::pdf);
    opts.set<dt::DTestOption::output_file>(std::string("move_family_tests.pdf"));

    return dt::run_module(
        tt::move_family_spec(),
        "djinterp::restd move family",
        "restd move-family unit tests",
        opts);
}
