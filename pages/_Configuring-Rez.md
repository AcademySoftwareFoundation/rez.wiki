## Overview

Rez has a good number of configurable settings. The default settings, and
documentation for every setting, can be found
[here](https://github.com/nerdvegas/rez/blob/master/src/rez/rezconfig.py).

Settings are determined in the following way:

- The setting is first read from the file *rezconfig.py* in the rez installation;
- The setting is then overridden if it is present in another settings file pointed at by the
  *REZ_CONFIG_FILE* environment variable. This can also be a path-like variable, in which case
  each file is read, and the results merged together;
- The setting is further overriden if it is present in *$HOME/.rezconfig*;
- The setting is overridden again if the environment variable *REZ_XXX* is present, where *XXX* is
  the uppercase version of the setting key. For example, "image_viewer" will be overriden by
  *REZ_IMAGE_VIEWER*.
- This is a special case applied only during a package build or release. In this case, if the
  package definition file contains a "config" section, settings in this section will override all
  others. See [here](#package-overrides).

It is fairly typical to provide your site-specific rez settings in a file that the environment
variable *REZ_CONFIG_FILE* is then set to for all your users. Note that you do not need to provide
a copy of all settings in this file - just provide those that are changed from the defaults.

## String Expansions

The following string expansions occur on all configuration settings:

* Any environment variable reference, in the form *${HOME}*;
* Any property of the *system* object, eg *{system.platform}*.

The *system* object has the following attributes:

* platform: The platform, eg 'linux';
* arch: The architecture, eg 'x86_64';
* os: The operating system, eg 'Ubuntu-12.04';
* user: The current user's username;
* home: Current user's home directory;
* fqdn: Fully qualified domain name, eg 'somesvr.somestudio.com';
* hostname: Host name, eg 'somesvr';
* domain: Domain name, eg 'somestudio.com';
* rez_version: Version of rez, eg '2.0.1'.

## Package Overrides

TODO

## Commandline Tool

You can use the *rez-config* command line tool to see what the current configured settings are.
Called with no arguments, it prints all settings; if you specify an argument, it prints out just
that setting:

    ]$ rez-config packages_path
    - /home/sclaus/packages
    - /home/sclaus/.rez/packages/int
    - /home/sclaus/.rez/packages/ext

Here is an example showing how to override settings using your own configuration file:

    ]$ echo 'packages_path = ["~/packages", "/packages"]' > myrezconfig.py
    ]$ export REZ_CONFIG_FILE=${PWD}/myrezconfig.py
    ]$ rez-config packages_path
    - /home/sclaus/packages
    - /packages

## Configuration Settings

Following is an alphabetical list of rez settings.

> [[media/icons/info.png]] Note that this list has been generated automatically
> from the [rez-config.py](https://github.com/nerdvegas/rez/blob/master/src/rez/rezconfig.py)
> file in the rez source, so you can also refer to that file for the same information.

__REZCONFIG_MD__
