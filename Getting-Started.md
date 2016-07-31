- [Installation](#installation)
- [Building Your First Package](#building-your-first-package)

## Installation

First, install Rez. Download the source, and from the source directory, run
(with DEST_DIR replaced with your install location):

    ]$ python ./install.py -v DEST_DIR

This installs the Rez command line tools. It will print a message at the end
telling you how to use Rez when the installation has completed. Rez is not a
normal Python package and so you do not typically install it with pip or setup.py.
Do *not* move the installation - re-install to a new location if you want to
change the install path. If you want to install rez for multiple operating
systems, perform separate installs for each of those systems.

Next, you need to create some essential Rez packages. The *rez-bind* tool creates
Rez packages that reference software already installed on your system. Use the
*--quickstart* argument to bind a set of standard packages (note that you may
require administrative privileges for some of them):

    ]$ rez-bind --quickstart
    Binding platform into /home/ajohns/packages...
    Binding arch into /home/ajohns/packages...
    Binding os into /home/ajohns/packages...
    Binding python into /home/ajohns/packages...
    Binding rez into /home/ajohns/packages...
    Binding rezgui into /home/ajohns/packages...
    Binding setuptools into /home/ajohns/packages...
    Binding pip into /home/ajohns/packages...

    Successfully converted the following software found on the current system into Rez packages:

    PACKAGE     URI
    -------     ---
    arch        /home/ajohns/packages/arch/x86_64/package.py
    os          /home/ajohns/packages/os/osx-10.11.5/package.py
    pip         /home/ajohns/packages/pip/8.0.2/package.py
    platform    /home/ajohns/packages/platform/osx/package.py
    python      /home/ajohns/packages/python/2.7.11/package.py
    rez         /home/ajohns/packages/rez/2.0.rc1.44/package.py
    rezgui      /home/ajohns/packages/rezgui/2.0.rc1.44/package.py
    setuptools  /home/ajohns/packages/setuptools/19.4/package.py

Now you should be able to create an environment containing Python. Try this:

    ]$ rez-env python -- which python
    /home/ajohns/packages/python-2.7.8/platform-linux/arch-x86_64/os-Ubuntu-12.04/bin/python


## Building Your First Package

Before building your first rez package, ensure that:

* The directory *$HOME/packages* exists and is writable;
* The [cmake](https://cmake.org/) tool is available.

The *rez-build* tool is used to build packages and install them locally (typically
to *$HOME/packages*). Once you've done that, you can use them via *rez-env*, just
like any other package:

    ]$ cd example_packages/hello_world
    ]$ rez-build --install
    ...
    ]$ rez-env hello_world -- hello
    Hello world!