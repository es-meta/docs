# Quick Start

This page runs the main tools once, so that you can see what each of them does.
It assumes that ESMeta is [installed](install.md).

## Run a JavaScript program

Write a small JavaScript program:

```bash
echo 'let x; x ??= class {}; print(typeof x);' > example.js
```

`esmeta eval` runs it by following the algorithms of ECMA-262. The `print`
function is provided by ESMeta, and the `-silent` option hides everything but
its output:

```
$ esmeta eval example.js -silent
"function"
```

No JavaScript engine is involved: ESMeta parses the program with the grammar of
ECMA-262 and evaluates it with the algorithms of ECMA-262. See
[JavaScript Parser](parser.md) and [JavaScript Interpreter](interpreter.md).

## Choose a version of ECMA-262

By default, ESMeta reads the version of ECMA-262 that its `ecma262` submodule
points to. The `-extract:target` option selects another version with a git tag,
a branch, or a commit:

```bash
esmeta eval example.js -silent -extract:target=es2026       # a tag
esmeta eval example.js -silent -extract:target=origin/main  # the latest draft
```

> [!NOTE]
> ESMeta is developed and tested against the version that the `ecma262` submodule
> points to (currently ES2026). Other versions can be extracted, but some steps
> may not be understood and the tools may behave differently, because the
> manually written parts are maintained only for that version.

## Check the types of the specification

`esmeta tycheck` analyzes the types in the algorithms of ECMA-262 and reports
the type errors it finds:

```
$ esmeta tycheck
...
[ReturnTypeMismatch] Block[7379] return statement in TypedArrayLength (step 9, 10:14(534)-10:74(594))
- expected: Int[NonNeg]
- actual  : Int
```

See [Specification Type Checker](typecheck.md).

## Run conformance tests

`esmeta test262-test` runs tests of [Test262](https://github.com/tc39/test262)
against the specification:

```
$ esmeta test262-test tests/test262/test/language/expressions/addition
...
- total: 48
  - not-supported (N): 3
  - pass (P): 45
- pass-rate: P/P = 45/45 (100.00%)
```

See [Conformance Testing](testing.md).

## Look inside

Each command is a sequence of _phases_, and most phases can write what they
produce to the `logs` directory:

```bash
esmeta extract -extract:log      # the extracted specification  -> logs/extract
esmeta compile -compile:log      # the IR functions             -> logs/compile
esmeta build-cfg -build-cfg:log  # the control-flow graphs      -> logs/cfg
```

See [Specification Extraction](extract.md) for how to read them, and
[Commands](commands.md) for the full list of commands and options.
