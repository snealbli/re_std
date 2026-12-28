# =============================================================================
# re_std [test]                                                   CMakeLists.txt
#
#   Test leaf for re_std/c/cstdint/dstdint.h: the conformance harness
# t_dstdint.c, built as a DTest suite (T_DSTDINT_DTEST), its own runner, with
# dstdint.c, whose type, limit and constant checks compile alongside. The
# harness's other builds, the matrix of language levels and backends and the
# freestanding check, are scripts/ci/check_dstdint.sh's.
#
# author(s): Samuel 'teer' Neal-Blim                            date: 2026.11.11
# =============================================================================

re_std_add_test(re_std_dstdint_tests
    SOURCES t_dstdint.c
            ../../../src/c/cstdint/dstdint.c
    DEFINES T_DSTDINT_DTEST=1)
