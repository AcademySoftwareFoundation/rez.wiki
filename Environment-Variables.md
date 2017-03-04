- [Resolved Environment Variables](#resolved-environment-variables)
- [Resolved Build Environment Variables](#resolved-build-environment-variables)
- [System Environment Variables](#system-environment-variables)

This chapter lists the environment variables that rez generates in certain
circumstances, as well as environment variables that you can set which affect
the operation of rez.

## Resolved Environment Variables

These are variables that rez generates within a resolved environment.

* **REZ_RXT_FILE** - Filepath of the current context (an rxt file).
* **REZ_USED** - Path to rez installation that was used to resolve this environment.
* **REZ_USED_IMPLICIT_PACKAGES** - The list of implicit packages used in the resolve.
* **REZ_USED_PACKAGES_PATH** - The package searchpath used for this resolve.
* **REZ_USED_RESOLVE** - The list of resolved packages, eg *"platform-linux utils-1.2.3"*.
* **REZ_USED_REQUEST** - The environment request string, eg *"maya-2017 maya_utils-1.3+"*.
  Does not include implicit packages.
* **REZ_USED_REQUESTED_TIMESTAMP** - The epoch time of this resolved environment,
  explicitly set by the user with (for example) the rez-env '\-\-time' flag; zero otherwise.
* **REZ_USED_TIMESTAMP** - The epoch time when this environment was resolved; OR,
  the value of REZ_USED_REQUESTED_TIMESTAMP, if non-zero.
* **REZ_USED_VERSION** - The version of rez used to resolve this environment.

Specifically, per-package, the following variables are generated. Note that for a given
package name, *"(PKG)"* in the variables below is the uppercased package name.

* **REZ_(PKG)_VERSION** - The version of the package.
* **REZ_(PKG)_BASE** - The base directory of the package installation, eg
  *"/packages/utils/1.0.0"*.
* **REZ_(PKG)_ROOT** - The root directory of the package installation (actually,
  the variant), eg *"/packages/utils/1.0.0/python-2.7"*.



## Resolved Build Environment Variables

These are variables that rez generates within a build environment; this is in
addition to those listed [here](#Resolved-Build-Environment-Variables).

## System Environment Variables

These are environment variables that the user can set, which affect the
operation of rez.