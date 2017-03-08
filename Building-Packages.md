- [Overview](#overview)
    - [The Build Environment](#the-build-environment)
    - [The Build System](#the-build-system)

## Overview

Rez packages can be built and locally installed using the *rez-build* tool. This
tool performs the following actions:

* Iterates over a package's variants;
* Constructs the build environment;
* Runs the build system within this environment.

Each build occurs within a *build path* - this is typically either a *build*
subdirectory, or a variant-specific subdirectory under *build*. For example, a
package with two python-based variants might look like this:

    +- package.py
    +- CMakeLists.txt (or other build file)
    +-build
      +-python-2.6  # build dir for python-2.6 variant
      +-python-2.7  # build dir for python-2.6 variant

The current working directory is set to the *build path* during a build.

### The Build Environment

The build environment is a rez resolved environment. Its requirement list is
constructed like so:

* First, the package's [requires](Package-Definition-Guide#requires) list is used;
* Then, the package's [build_requires](Package-Definition-Guide#build_requires) is
  appended. This is transitive - the *build_requires* of all other packages in the
  environment are also used;
* Then, the package's [private_build_requires](Package-Definition-Guide#private-build_requires)
  is appended (unlike *build_requires*, it is not transitive).
* Finally, if the package has variants, the current variant's requirements are
  appended.

A standard list of environment variables is also created (all beginning with *REZ_BUILD_*) -
you can see the full list [here](Environment-Variables#resolved-build-environment-variables).

The build system is then invoked within this environment, for each variant.

### The Build System

Rez supports multiple build systems, and new ones can be added as plugins. When a
build is invoked, the build system is detected automatically. For example, if a
*CMakeLists.txt* file is found in the package's root directory, the *cmake* build
system is used. A package can also explicitly specify its build command using the
[build_command](Package-Definition-Guide#build_command) package attribute.