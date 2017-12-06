- [Overview](#overview)

## Overview











(dump from google-group post while we wait for real documentation)

* $] rez-env foo bah -o foo.rxt  # create context
* $] rez-suite --create mysuite  # create empty suite
* $] rez-suite -a foo.rxt -c foo mysuite # add context to suite, label it 'foo'.

That's it. Repeat 3rd step to add as many contexts as you like. Add ./mysuite/bin to PATH and you've activated the suite.

Note that the 'tools' attribute of your packages has to be correct - these are what get exposed in the suite. You can also do things like add prefix/suffix per context, to avoid tool name clashes etc (eg in one suite you could have maya and maya_beta, coming from 2 different contexts).