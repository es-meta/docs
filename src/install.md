# Installation

ESMeta is written in Scala and requires
[JDK 21+](https://www.oracle.com/java/technologies/downloads/) and
[sbt](https://www.scala-sbt.org/), a build tool for Scala. Install them first.

## Download

```bash
git clone https://github.com/es-meta/esmeta.git
cd esmeta
```

The `main` branch has the latest changes. To use a released version, check out
its tag (the releases are listed on the
[release page](https://github.com/es-meta/esmeta/releases)):

```bash
git checkout v0.8.2
```

## Environment variables

Add the following lines to `~/.bashrc` (or `~/.zshrc`), where
`<path to ESMeta>` is the absolute path of the cloned repository:

```bash
export ESMETA_HOME="<path to ESMeta>"  # IMPORTANT!!!
export PATH="$ESMETA_HOME/bin:$PATH"   # for the `esmeta` executable
source $ESMETA_HOME/.completion        # for auto-completion
```

ESMeta reads ECMA-262, Test262, and its own resources from `ESMETA_HOME`, so
the commands fail when it is not set.

## Build

The following command updates the git submodules (ECMA-262 and Test262), builds
the executable `bin/esmeta`, and turns on the auto-completion:

```bash
git submodule update --init && sbt assembly && source .completion
```

## Check

Run `esmeta` without arguments. It prints a welcome message when the
installation is successful:

```
$ esmeta
Welcome to ESMeta v0.8.2 - ECMAScript Specification Metalanguage.
Please type `esmeta help` to see the help message.
```

Now you can follow the [Quick Start](start.md).
