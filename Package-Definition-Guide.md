* [Overview](#overview)
* [Package Attributes](#package-attributes)
    * [authors](#package-attributes-authors)
    * [build_requires](#package-attributes-build_requires)
    * [commands](#package-attributes-commands)
    * [description](#package-attributes-description)
    * [name](#package-attributes-name)
    * [help](#package-attributes-help)
    * [post_commands](#package-attributes-post_commands)
    * [pre_commands](#package-attributes-pre_commands)
    * [private_build_requires](#package-attributes-private_build_requires)
    * [requires](#package-attributes-requires)
    * [tools](#package-attributes-tools)
    * [uuid](#package-attributes-uuid)
    * [version](#package-attributes-version)


<h2 id="overview">Overview</h2>

Packages are defined by a *package definition file*. This is typically a file named *package.py* 
that is located in the root directory of each package install. For example, given package 
repository location */packages/inhouse*, the package definition file for package "foo-1.0.0" would 
be */packages/inhouse/foo/1.0.0/package.py*.

<h2 id="package-attributes">Package Attributes</h2>

Following is a list, in alphabetical order, of every attribute that a user can define in a package 
definition file. Each entry specifies the data type, and includes a code snippet.

<h3 id="package-attributes-authors">authors</h3>
*List of string*

    authors = ["jchrist", "sclaus"]

Package authors. Should be in order, starting with the major contributor.

<h3 id="package-attributes-build_requires">build_requires</h3>
*List of string*

    build_requires = [
        "cmake-2.8",
        "doxygen"
    ]

This is the same as *requires*, except that these dependencies are only included during a build.

<h3 id="package-attributes-commands">commands</h3>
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

<h3 id="package-attributes-description">description</h3>
*String*

    description = "Library for communicating with the dead."

This is a general description of the package. It should not mention details about a particular
version of the package, just about the package in general.
<h3 id="package-attributes-name">name</h3>
*String*

    name = "maya_utils"

This is the name of the package. Alphanumerics and underscores are allowed. Name is case sensitive.

<h3 id="package-attributes-help">help</h3>

*String*

    help = "https://github.com/nerdvegas/rez/wiki"

URL for package webpage, or, if a string containing spaces, a command to run. You can show the help 
for a package using the *rez-help* command line tool.

<h3 id="package-attributes-post_commands">post_commands</h3>
*Function*

    def post_commands():
        env.FOO_PLUGIN_PATH.append("@")

Similar to *pre_commands*, but runs in a final phase rather than the first. See that attribute for 
further details.

<h3 id="package-attributes-pre_commands">pre_commands</h3>
*Function*

    def pre_commands():
        import os.path
        env.FOO_PLUGIN_PATH = os.path.join(this.root, "plugins")

This is the same as *commands*, except that all packages' *pre_commands* are executed in a first 
pass; then, all *commands* are run in a second; and lastly, *post_commands* are all run in a third 
phase. It is sometimes useful to ensure that some of a package's commands are run before, or after 
all others, and using pre/post_commands is a way of doing that.

<h3 id="package-attributes-private_build_requires">private_build_requires</h3>
*List of string*

    private_build_requires = [
        "cmake-2.8",
        "doxygen"
    ]

This is the same as *build_requires*, except that these dependencies are only included if this 
package is being built. Contrast this with *build_requires*, whose dependencies are included if a 
build is occurring - regardless of whether this package specifically is being built, or whether 
this package is a dependency of the package being built.

<h3 id="package-attributes-requires">requires</h3>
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

<h3 id="package-attributes-tools">tools</h3>
*List of string*

    tools = [
        "houdini",
        "hescape",
        "hython"
    ]

This is a list of tools that the package provides. This entry is important later on when we talk
about suites.

<h3 id="package-attributes-uuid">uuid</h3>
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

<h3 id="package-attributes-version">version</h3>
*String*

    version = "1.0.0"

This is the version of the package. See 
[here](https://github.com/nerdvegas/rez/wiki/Basic-Concepts#versions) for further details on valid 
package versions.
