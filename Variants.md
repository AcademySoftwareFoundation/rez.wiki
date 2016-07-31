- [Overview](#overview)
- [Disk Structure](#disk-structure)
- [Platform As Variant](#platform-as-variant)
- [Single Variants](#single-variants)
- [Why Use Variants?](#why-use-variants)

## Overview

Packages in rez can contain different *variants*. Think of these as different
flavors of the same package version. Each variant has one or more package
dependencies that differ to the other variants in the same package.

Use of variants is best illustrated with an example. Consider a maya plugin,
*my_maya_plugin*. Let us assume that there are two active versions of maya
currently in use at your studio - *2016.sp2* and *2017*. If your plugin is compiled,
you may need to build it separately for each maya version, even though the source
is no different.

You would use *variants* to create a version of your plugin that will work with
both maya versions. Consider the following package definition for our plugin:

    name = "my_maya_plugin"

    version = "1.0.0"

    requires = [
        "openexr-2.2"
    ]

    variants = [
        ["maya-2016.sp2"],
        ["maya-2017]
    ]

When you build and install this package, two separate builds will occur - one
using *maya-2016.sp2*, and the other *maya-2017*. When an environment is resolved
that includes *my_maya_plugin*, the correct variant will be selected depending on
the version of maya present. Only one variant of a package is ever used in a
given configured environment.

Each variant entry is a list of dependencies, no different to the packages listed
in the *requires* field. These dependencies are appended to the *requires* list
for each variant. Thus the first variant requires *openexr-2.2* and *maya-2016.sp1*,
and the second variant requires *openexr-2.2* and *maya-2017*.

## Disk Structure

Package variants are stored within the package, under subdirectories that match
the variant requirements. For example, continuing on with our *my_maya_plugin*
package, the installation of that package would look like so:

    /rez/packages/my_maya_plugin/1.0.0/maya-2016.sp2/<PAYLOAD>
                                      /maya-2017/<PAYLOAD>

The anatomy of a package with variants is illustrated in the following diagram:

<p align="center">
<a href="https://github.com/nerdvegas/rez/wiki/media/pkg_path_anatomy.png">
<img src="https://github.com/nerdvegas/rez/wiki/media/pkg_path_anatomy.png">
</a></p>

The *root* of a package is the root directory of its current variant (the one
the current environment is configured to use); the *base* of a package is the
directory containing its variants. In a package that does not have variants,
*base* and *root* are the same.

## Platform As Variant

It is not uncommon to see the platform, architecture and/or operating system
packages in package variants (recall that rez represents these as packages). For
example, you might see variants like this:

    # in package.py
    variants = [
        ["platform-linux", "arch-x86_64", "os-Ubuntu-12.04"],
        ["platform-linux", "arch-x86_64", "os-Ubuntu-16.04"]
    ]

This indicates that the package has been built for multiple platforms. The correct
variant will be selected for you, because you probably have the relevant
[implicit packages](https://github.com/nerdvegas/rez/wiki/Basic-Concepts#implicit-packages)
set to limit packages to the current platform.

## Single Variants

You may often see packages with just one variant. There are two reasons for this:

* *Future proofing*. Let's say you have a compiled package that links against python.
  It may currently support *python-2.7*, however it's conceivable that support for
  newer python versions may be added later. It is not possible to add new variants
  to a package that does not have any; so by adding the *python-2.7* variant now,
  you can add variants later without needing to move to a newer version.
* *Installation path*. People often expect to see platform, architecture and/or
  operating system information in the installation path of a piece of software (and
  may also expect the same of python version, or other core packages). By putting
  these dependencies into a variant, we ensure that they appear in the installation
  path of the package.

## Why Use Variants?

Variants are a powerful mechanism in rez. They avoid the need to maintain separate
branches of a package in order to support varying dependencies. You may have had
problems in the past where a common library depends on, say, boost, and is used in
various DCCs (maya, nuke etc), and depended on by many other packages in your
pipeline. When a DCC moves to a new version of boost (or python, or OIIO, etc)
you now have to branch this library, which potentially affects many other packages.
The problem gets worse if you have multiple dependencies with varying versions.
Variants solve that problem - you simply add another boost variant to your library,
and other dependent packages are not affected. Rez will correctly select the
package variant that does not conflict with the resolved environment.