- [Resolved Environment Variables](#resolved-environment-variables)
- [Resolved Build Environment Variables](#resolved-build-environment-variables)
- [System Environment Variables](#system-environment-variables)

This chapter lists the environment variables that rez generates in certain
circumstances, as well as environment variables that you can set which affect
the operation of rez.

## Resolved Environment Variables

These are variables that rez generates within a resolved environment.

* **REZ_USED**: Path to rez installation that was used to resolve this environment.
* **REZ_USED_VERSION**: The version of rez used to resolve this environment.
* **REZ_USED_TIMESTAMP**: The epoch time when this environment was resolved; OR,
   the value of REZ_USED_REQUESTED_TIMESTAMP, if non-zero.
* **REZ_USED_REQUESTED_TIMESTAMP**: The epoch time of this resolved environment,
   explicitly set by the user with (for example) the rez-env '\-\-time' flag; zero otherwise.



Name               | Description
-------------------|-------------
REZ_USED | Path to rez installation that was used to resolve this environment.
REZ_USED_VERSION | The version of rez used to resolve this environment.
REZ_USED_TIMESTAMP | The epoch time when this environment was resolved; OR, the value of REZ_USED_REQUESTED_TIMESTAMP, if non-zero.
REZ_USED_REQUESTED_TIMESTAMP | The epoch time of this resolved environment, explicitly set by the user with (for example) the rez-env '\-\-time' flag; zero otherwise.



## Resolved Build Environment Variables

These are variables that rez generates within a build environment; this is in
addition to those listed [here](#Resolved-Build-Environment-Variables).

## System Environment Variables

These are environment variables that the user can set, which affect the
operation of rez.