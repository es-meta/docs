# Commands

```bash
esmeta <command> <option>* <filename>*
```

`esmeta help` prints all the commands and options, and `esmeta help <command>`
prints the ones for a command.

## Commands and phases

A command runs a sequence of _phases_. Each phase takes the result of the
previous one.

| Command        | Phases                                              | Description                                         |
| -------------- | --------------------------------------------------- | --------------------------------------------------- |
| `extract`      | `extract`                                           | extract a specification from ECMA-262 (`spec.html`) |
| `compile`      | `extract` → `compile`                               | compile the specification to an IR program          |
| `build-cfg`    | `extract` → `compile` → `build-cfg`                 | build a control-flow graph (CFG) from the IR program |
| `parse`        | `extract` → `parse`                                 | parse a JavaScript file                             |
| `eval`         | `extract` → `compile` → `build-cfg` → `eval`        | evaluate a JavaScript file                          |
| `web`          | `extract` → `compile` → `build-cfg` → `web`         | start a web server for the double debugger          |
| `tycheck`      | `extract` → `compile` → `build-cfg` → `tycheck`     | check the types of ECMA-262                         |
| `test262-test` | `extract` → `compile` → `build-cfg` → `test262-test` | run Test262 tests                                  |
| `fuzz`         | `extract` → `compile` → `build-cfg` → `fuzz`        | synthesize JavaScript programs                      |
| `inject`       | `extract` → `compile` → `build-cfg` → `inject`      | inject assertions into a JavaScript file            |
| `mutate`       | `extract` → `compile` → `build-cfg` → `mutate`      | mutate a JavaScript program                         |
| `gen-poly`     | `extract` → `gen-poly`                              | generate a polyfill library                         |
| `yet-check`    | `yet-check`                                         | compare the steps and types that are not understood between two versions |

## Options

An option belongs to a phase and is written as `-<phase>:<option>` or
`-<phase>:<option>=<value>`. Because a command runs several phases, it accepts
the options of all of them. For example, `eval` accepts the options of
`extract`:

```bash
esmeta eval example.js -extract:target=es2026 -eval:timeout=10
```

The options of each phase are explained in the page of the tool:

| Phase                          | Page                                              |
| ------------------------------ | ------------------------------------------------- |
| `extract`                      | [Specification Extraction](extract.md)            |
| `compile`                      | [Intermediate Representation](ir.md)              |
| `build-cfg`                    | [Control-Flow Graph](cfg.md)                      |
| `parse`                        | [JavaScript Parser](parser.md)                    |
| `eval`                         | [JavaScript Interpreter](interpreter.md)          |
| `web`                          | [Double Debugger and Visualizer](debugger.md)     |
| `tycheck`                      | [Specification Type Checker](typecheck.md)        |
| `test262-test`, `fuzz`, `inject` | [Conformance Testing](testing.md)               |
| `gen-poly`                     | [Polyfill Generator](polyfill.md)                 |

## Global options

The following options work with every command.

| Option                | Description                                                     |
| --------------------- | --------------------------------------------------------------- |
| `-silent`             | do not show the final result                                    |
| `-error`              | show the stack trace of an error                                |
| `-status`             | exit with status 1 when the command fails                       |
| `-time`               | show how long the command took                                  |
| `-test262dir=<path>`  | the directory of Test262 (default: `$ESMETA_HOME/tests/test262`) |
