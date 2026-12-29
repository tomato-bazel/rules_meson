load("@rules_cc//cc:defs.bzl", "cc_binary", "cc_library")

genrule(
    name = "gen_version",
    outs = [
        "version.h",
    ],
    cmd = "echo \"#define DEMO_VERSION 1\" > $@",
)

cc_library(
    name = "core",
    srcs = [
        "core.c",
    ],
    copts = [
        "-Wall",
        "-O0",
        "-g",
    ],
    defines = [
        "CORE_BUILD",
    ],
    includes = [
        ".",
        "inc",
    ],
)

cc_binary(
    name = "app",
    srcs = [
        "main.c",
    ],
    copts = [
        "-Wall",
        "-O0",
        "-g",
    ],
    includes = [
        ".",
        "inc",
    ],
    deps = [
        ":core",
    ],
)
