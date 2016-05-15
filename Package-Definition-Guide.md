- [Overview](#overview)
- [Package Attributes](#package-attributes)
    - [authors](#authors)
    - [build_requires](#build_requires)
    - [commands](#commands)
    - [config](#config)
    - [description](#description)
    - [has_plugins](#has_plugins)
    - [help](#help)
    - [name](#name)
    - [plugin_for](#plugin_for)
    - [post_commands](#post_commands)
    - [pre_commands](#pre_commands)
    - [private_build_requires](#private_build_requires)
    - [requires](#requires)
    - [tools](#tools)
    - [uuid](#uuid)
    - [variants](#variants)
    - [version](#version)

## Overview

Packages are defined by a *package definition file*. This is typically a file named *package.py*
that is located in the root directory of each package install. For example, given package
repository location */packages/inhouse*, the package definition file for package "foo-1.0.0" would
be */packages/inhouse/foo/1.0.0/package.py*.

## Package Attributes

Following is a list, in alphabetical order, of every attribute that a user can define in a package
definition file. Each entry specifies the data type, and includes a code snippet.

### authors
*List of string*

    authors = ["jchrist", "sclaus"]

Package authors. Should be in order, starting with the major contributor.

### build_requires
*List of string*

    build_requires = [
        "cmake-2.8",
        "doxygen"
    ]

This is the same as *requires*, except that these dependencies are only included during a build
(typically invoked using the *rez-build* tool).

### commands
*Function*

    def commands():
        env.PYTHONPATH.append("{root}/python")
        env.PATH.append("{root}/bin")

This is a block of python code which tells rez how to update an environment so that this package can
be used. There is a python API provided (see
[here](https://github.com/nerdvegas/rez/wiki/Package-Commands)
for more details) that lets you do things such as:

* set, unset, prepend and append environment variables;
* create aliases;
* source scripts;
* print messages.

In this example, the 'foo' package is appending a path to $PYTHONPATH, and appending a path to $PATH.
The special string "{root}" will expand out to the install location of the package. This is a fairly
typical example.

### config

    with scope("config"):
        release_packages_path = "/software/packages/apps"

Packages are able to override rez configuration settings. This is useful in some cases; for example,
we may want a package to release to a different directory than the default (as this example shows).
See [here](https://github.com/nerdvegas/rez/wiki/Configuring-Rez) for more details.

### description
*String*

    description = "Library for communicating with the dead."

This is a general description of the package. It should not mention details about a particular
version of the package, just about the package in general.

### has_plugins
*Boolean*

    has_plugins = True

Indicates that the package is an application that may have plugins. These plugins are often made
available as rez packages also.

### help
*String*

    help = "https://github.com/nerdvegas/rez/wiki"

URL for package webpage, or, if a string containing spaces, a command to run. You can show the help
for a package using the *rez-help* command line tool.

### name
*String*

    name = "maya_utils"

This is the name of the package. Alphanumerics and underscores are allowed. Name is case sensitive.

### plugin_for
*String*

    plugin_for = "maya"

Provided if this package is a plugin of another package. For example, this might be a maya plugin.

### post_commands
*Function*

    def post_commands():
        env.FOO_PLUGIN_PATH.append("@")

Similar to *pre_commands*, but runs in a final phase rather than the first. See that attribute for
further details.

### pre_commands
*Function*

    def pre_commands():
        import os.path
        env.FOO_PLUGIN_PATH = os.path.join(this.root, "plugins")

This is the same as *commands*, except that all packages' *pre_commands* are executed in a first
pass; then, all *commands* are run in a second; and lastly, *post_commands* are all run in a third
phase. It is sometimes useful to ensure that some of a package's commands are run before, or after
all others, and using pre/post_commands is a way of doing that.

### private_build_requires
*List of string*

    private_build_requires = [
        "cmake-2.8",
        "doxygen"
    ]

This is the same as *build_requires*, except that these dependencies are only included if this
package is being built. Contrast this with *build_requires*, whose dependencies are included if a
build is occurring - regardless of whether this package specifically is being built, or whether
this package is a dependency of the package being built.

### requires
*List of string*

    requires = [
        "python-2",
        "maya-2016",
        "maya_utils-3.4+<4"
    ]

This is a list of other packages that this package depends on. A rez package should list all the
packages it needs - someone should be able to use your package without needing to know about how it
works internally - and this includes needing to know its dependencies.

Rez has a syntax for these package requests. For example, "python-2.6" is a package request which
covers the range of all python packages starting with 2.6 - for example, "python-2.6.0",
"python-2.6.4" (it is not simply a prefix - "python-2.65" is not within the request). When you
request a package, you are asking rez for any version within this request, although rez will aim to
give you the latest possible version.

### tools
*List of string*

    tools = [
        "houdini",
        "hescape",
        "hython"
    ]

This is a list of tools that the package provides. This entry is important later on when we talk
about suites.

### uuid
*String*

    uuid = "489ad32867494baab7e5be3e462473c6"

This string should uniquely identify this *package family* - in other words, all the versions of a
particular package, such as 'maya'. It is used to detect the case where two unrelated packages that
happen to have the same name are attempted to be released. If rez detects a uuid mismatch, it will
abort the release.

You should set the uuid on a new package once, and not change it from then on. The format of the
string doesn't actually matter, but you'd typically use a true UUID, and you can generate one
like so:

    ]$ python -c 'import uuid; print uuid.uuid4().hex'

### variants
*List of list of string*

    variants = [
        ["maya-2015.3"],
        ["maya-2016.1"],
        ["maya-2016.7"]
    ]

A package can contain *variants* - think of them as different flavors of the same package version,
but with differing dependencies. See the
[variants chapter](https://github.com/nerdvegas/rez/wiki/Variants) for further details.

### version
*String*

    version = "1.0.0"

This is the version of the package. See
[here](https://github.com/nerdvegas/rez/wiki/Basic-Concepts#versions) for further details on valid
package versions.