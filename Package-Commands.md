- [Overview](#overview)
- [Objects](#objects)
    - [env](#env)
        - [env.append](#envappend)
- [Order Of Command Execution](#order-of-command-execution)
- [Variable Prepending and Appending](#variable-prepending-and-appending)
- [String Expansion](#string-expansion)

## Overview

Package definition files (*package.py*) usually define a *commands* section. This is a python
function that determines how the environment is configured in order to include the package.

Consider the simple example:

    def commands():
      env.PYTHONPATH.append("{root}/python")
      env.PATH.append("{root}/bin")

This is a typical case, where a package adds its source path to PYTHONPATH, and its tools to
PATH. The "{root}" string expands to the installation directory of the package.

When a rez environment is configured, every package in the resolve list has its *commands* section
interpreted and converted into shell code (the language - bash or other - depends on the platform
and is extensible). The resulting shell code is sourced, and this configures the environment.
Within a configured environment, the variable *REZ_CONTEXT_FILE* points at this shell code, and the
command *rez-context --interpet* prints it.

## Objects

Various objects and functions are available to add *commands* functions. For example, *env* is
a dict-like object that represents all the environment variables being constructed in the target
environment.

Following is a list of the objects and functions available.

### env
*Dict-like object*

    env.PATH.append("{root}/bin")
    env.PYTHONPATH.prepend("{root}/python")
    env.FOO_DEBUG = 1

The *env* object represents the environment dict of the configured environment. Note that this is
different from the standard python *os.environ* dict, which represents the current environment,
not the one being configured. If a prior package's *commands* set a variable via the *env* object,
it will be visible only via *env*, not *os*.

The *env* object also provides the following functions:

#### env.append

Appends a value to an environment variable. By default this will use the *os.pathsep* delimiter
between list items, but this can be overridden using the config setting *env_var_separators*. See
[here](#variable-prepending-and-appending) for further information on the behavior of this function.

## Order Of Command Execution

TODO

## Variable Prepending and Appending

TODO

## String Expansion

TODO