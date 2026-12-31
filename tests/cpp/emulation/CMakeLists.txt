#*******************************************************************************
# re_std [test]                                                   CMakeLists.txt
#
# Test leaf for the probes of how later language features can be written at
# C++98: the standalone program of tests/unintegrated, where it stands, at both
# ends, as re_std_emulation_probes_cxx<level>.
#
# path:      /tests/cpp/emulation/CMakeLists.txt
# link(s):   TBA
# SPDX-License-Identifier: MIT
# author(s): Samuel 'teer' Neal-Blim                         created: 2026.12.23
#                                                            revised: 2026.12.23
#*******************************************************************************

re_std_add_test(re_std_emulation_probes
    SOURCES ../../unintegrated/cpp/emulation_probes.cpp
    LEVELS  98 23)
