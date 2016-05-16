- [Overview](#overview)

## Overview

Rez has a good number of configurable settings. The default settings, and
documentation for every setting, can be found
[here](https://github.com/nerdvegas/rez/blob/master/src/rez/rezconfig.py).

Settings are determined in the following way:

- The setting is first read from this file;
- The setting is then overridden if it is present in another settings file pointed at by the
  $REZ_CONFIG_FILE environment variable;
- The setting is further overriden if it is present in $HOME/.rezconfig;
- The setting is overridden again if the environment variable $REZ_XXX is present, where XXX is the
  uppercase version of the setting key. For example, "image_viewer" will be overriden by
  $REZ_IMAGE_VIEWER.
- This is a special case applied only during a package build or release. In this case, if the
  package definition file contains a "config" section, settings in this section will override all
  others.