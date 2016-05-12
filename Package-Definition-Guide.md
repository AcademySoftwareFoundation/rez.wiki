## Overview

Packages are defined by a *package definition file*. This is typically a file named *package.py* that is located in the root directory of each package install. For example, given package repository location */packages/internal*, the package definition file for package "foo-1.0.0" would be */packages/internal/foo/1.0.0/package.py*.

## Package Attributes

Following is a list, in alphabetical order, of every attribute that can be found in a package definition file.

### authors
*List of string*

Package authors. Should be in order, starting with the major contributor.

### commands
*Function*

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

### description
*String*

This is a general description of the package. It should not mention details about a particular
version of the package, just about the package in general.
### name
*String*

This is the name of the package. Alphanumerics and underscores are allowed. Name is case sensitive.

### requires
*List of string*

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

This is a list of tools that the package provides. This entry is important later on when we talk
about suites.

### version
*String*

This is the version of the package. You can use as many or as little version tokens as you like.
Here we have 3 - a major, minor and patch version. Alphanumerics and underscores are allowed.

