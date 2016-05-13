# Table of Contents
            - [context](#context)
            - [local package path](#local-package-path)
            - [package](#package)
            - [package commands](#package-commands)
            - [package definition file](#package-definition-file)
            - [package repository](#package-repository)
            - [package request](#package-request)
            - [package search path](#package-search-path)
            - [request](#request)
            - [resolve](#resolve)
            - [rez-config](#rez-config)
            - [rez-env](#rez-env)
            - [version](#version)
            - [version conflict](#version-conflict)
            - [version range](#version-range)

[
<a href="#context">context</a> |
<a href="#local_package_path">local package path</a> |
<a href="#package">package</a> |
<a href="#package_commands">package commands</a> |
<a href="#package_definition_file">package definition file</a> |
<a href="#package_repository">package repository</a> |
<a href="#package_request">package request</a> |
<a href="#package_search_path">package search path</a> |
<a href="#request">request</a> |
<a href="#resolve">resolve</a> |
<a href="#rez_config">rez-config</a> |
<a href="#rez_env">rez-env</a> |
<a href="#version">version</a> |
<a href="#version_conflict">version conflict</a> |
<a href="#version_range">version range</a>
]

***

<a name="context" />
##### context
An object containing everything about an environment resolve. Contexts can be stored in
  .rxt files, and used to reconstruct the same environment at a later date.

<a name="local_packages_path" />
##### local package path
Path to package repository where locally-developed packages are installed to. This path typically
appears at the front of the packages search path. It is typically `~/packages`.

<a name="package" />
##### package
A versioned piece of software - the things that rez manages.

<a name="package_commands" />
##### package commands
A block of python code in the package definition file that determines how the package updates the
environment it is used in.

<a name="package_definition_file" />
##### package definition file
A file, such as 'package.py', that defines everything we want to know about a package, including
its dependencies. Every package has one.

<a name="package_repository" />
##### package repository
A place where packages are stored - usually a directory on disk.

<a name="package_request" />
##### package request
A string describing a request for a package, such as "python-2.6+", "foo==1.0.0".

<a name="package_search_path" />
##### package search path
Search path that rez uses to find packages.

<a name="request" />
##### request
A list of package requests, such as ("python-2.6+", "foo-1", "bah==2.3.3").

<a name="resolve" />
##### resolve
A list of packages resulting from resolving a request with the dependency solver.

<a name="rez_config" />
##### rez-config
A command line tool that shows the current rez configuration settings.

<a name="rez_env" />
##### rez-env
A command line tool that places the user into a newly resolved environment.

<a name="version" />
##### version
A version number, such as "1", "2.0", "1.5.3alpha".

<a name="version_conflict" />
##### version conflict
Two requests for the same package that do not overlap. For example, ("python-2.5", "python-2.7").

<a name="version_range" />
##### version range
A string describing a range of possible versions, such as "4+", "<2.1", "3.0", "1.1+<2", "==4.2.2".