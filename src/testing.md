# Conformance Testing

A conformance test checks that an implementation of JavaScript behaves as
ECMA-262 says. ESMeta uses the mechanized specification for conformance tests in
two directions: it runs the existing tests against the specification, and it
synthesizes new tests from the specification.

## Running Test262

[Test262](https://github.com/tc39/test262) is the official conformance test
suite of ECMA-262. `esmeta test262-test` runs its tests with the
[interpreter](interpreter.md). Since the interpreter is the specification, a
failing test means that the test and the specification disagree, or that ESMeta
does not understand some part of the specification yet.

Without a path, it runs all the tests in `tests/test262`. With paths, it runs
only the given files or directories.

```
$ esmeta test262-test tests/test262/test/language/expressions/addition
...
- time: 5,134 ms [00:05]
- total: 48
  - not-supported (N): 3
    - non-strict: 1
    - large: 1
    - feature: 1
      - Date: 1
  - pass (P): 45
- pass-rate: P/P = 45/45 (100.00%)
```

Some tests are not supported and are skipped, for example tests for
non-strict mode code and tests that take too long. The summary shows how many
were skipped for each reason.

| Option                         | Description                                                             |
| ------------------------------ | ----------------------------------------------------------------------- |
| `-test262-test:target=`        | the git version of Test262 to use (default: the current version)        |
| `-test262-test:features=`      | run only the tests of the given features, separated by commas           |
| `-test262-test:concurrent=`    | the number of threads (0 or less: decided automatically)                |
| `-test262-test:timeout=`       | the time limit of each test in seconds (default: no limit)              |
| `-test262-test:progress`       | show a progress bar                                                     |
| `-test262-test:coverage`       | measure the node and branch coverage of the specification               |
| `-test262-test:k-fs=`, `-test262-test:cp` | measure feature-sensitive coverage (see below)               |
| `-test262-test:tycheck`        | check the types of the specification values while running               |
| `-test262-test:with-yet`       | also run the tests that are currently ignored for unknown issues        |
| `-test262-test:log`, `-test262-test:detail-log` | write logs to `logs/test262`                           |

## Synthesizing programs

`esmeta fuzz` synthesizes JavaScript programs that exercise the specification.
It keeps a pool of programs, mutates them, runs each new program with the
interpreter, and keeps the ones that reach a part of the specification that no
earlier program reached. The measure is the _coverage of the specification_:
which nodes and branches of the [control-flow graph](cfg.md) were executed.

```bash
esmeta fuzz -fuzz:duration=3600 -fuzz:out=out  # for an hour
```

The output directory contains the following.

| File                   | Content                                                        |
| ---------------------- | -------------------------------------------------------------- |
| `minimal/`             | the synthesized programs that are kept                         |
| `node-coverage.json`   | the covered nodes                                              |
| `branch-coverage.json` | the covered branches                                           |
| `target-conds.json`    | the covered branches whose other side is not covered yet (the next targets) |
| `constructor.json`     | the settings of the run (`k-fs`, `cp`, and the timeout)        |
| `unreach-funcs`        | the functions that were never reached                          |

**Feature-sensitive coverage** counts a node again when it is reached through a
different language feature. With `-fuzz:k-fs=<k>`, a node is distinguished by
the last _k_ features on the call stack, and `-fuzz:cp` also distinguishes the
call path from the feature.

```bash
esmeta fuzz -fuzz:k-fs=2 -fuzz:cp -fuzz:out=out
```

| Option               | Description                                                           |
| -------------------- | --------------------------------------------------------------------- |
| `-fuzz:out=`         | the directory for the synthesized programs                            |
| `-fuzz:duration=`    | how long to fuzz, in seconds (default: no limit)                      |
| `-fuzz:trial=`       | the number of trials (default: no limit)                              |
| `-fuzz:timeout=`     | the time limit of each program in seconds (default: 1)                |
| `-fuzz:seed=`        | the seed of the random number generator                               |
| `-fuzz:init=`        | the initial pool of programs to start from                            |
| `-fuzz:k-fs=`, `-fuzz:cp` | feature-sensitive coverage                                       |
| `-fuzz:log`, `-fuzz:log-interval=` | write logs, every given number of seconds (default: 600) |

## Injecting assertions

A synthesized program alone is not a test: it needs the expected result.
`esmeta inject` runs a program with the interpreter and adds assertions that
describe the final state the specification gives, which turns the program into
a conformance test for JavaScript engines.

```bash
echo 'var x = 1 + 2; var o = { p: x };' > a.js
esmeta inject a.js -inject:out=a.test.js
```

```js
// [EXIT] normal
var x = 1 + 2; var o = { p: x };
// Assertions
$assert.sameValue(Object.getPrototypeOf(globalThis["o"]), Object.prototype);
$assert.sameValue(Object.isExtensible(globalThis["o"]), true);
$assert.notCallable(globalThis["o"]);
$assert.notConstructable(globalThis["o"]);
$verifyProperty(globalThis["o"], "p", {
  value: 3.0,
  writable: true,
  enumerable: true,
  configurable: true,
});
$assert.sameValue(globalThis["x"], 3.0);
```

The first line records how the program ends (normally, or with which error).
With `-inject:defs`, the file starts with `"use strict";` and the definitions of
the helpers such as `$assert` are put in front of the assertions, so that the
file runs on a JavaScript engine by itself.

| Option          | Description                                              |
| --------------- | -------------------------------------------------------- |
| `-inject:out=`  | the path of the test to write                            |
| `-inject:defs`  | prepend the definitions of the assertion helpers         |
| `-inject:log`   | write logs                                               |

- [ICSE 2021] J. Park et al. [JEST: N+1-version Differential Testing of Both
  JavaScript Engines and
  Specification](https://doi.org/10.1109/ICSE43902.2021.00015)
- [PLDI 2023] J. Park et al. [Feature-Sensitive Coverage for Conformance Testing
  of Programming Language Implementations](https://doi.org/10.1145/3591240)
- [TOSEM 2026] K. Lee et al. [Selective Feature-Sensitive Coverage for Conformance
  Testing of Programming Languages](https://doi.org/10.1145/3808231)
