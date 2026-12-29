<!-- Generated from //docs:README.md.tmpl. Edit that file, then: bazel run //docs:module_readme.write -->
# rules_meson

Hermetic **meson + ninja** for Bazel — build meson projects reproducibly under
Bazel with pinned, downloaded meson/ninja toolchains.

## Use it

Add the registry to `.bazelrc`. Bazel asks registries in order, so keep it first:

```
common --registry=https://registry.tbzl.dev/
common --registry=https://bcr.bazel.build/
```

Then in `MODULE.bazel`:

```starlark
bazel_dep(name = "rules_meson", version = "0.0.2")

# MODULE.bazel — resolves from the fastverk registry (registry.fastverk.com)
```

See the package `BUILD.bazel` / `defs.bzl` for the rules. Part of the
tomato-bazel distribution.
