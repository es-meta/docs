# Specification Type Checker

`esmeta tycheck` checks the types in the algorithms of ECMA-262. It finds bugs
in the _specification_, not in JavaScript programs: for example, an algorithm
that returns a value its declared return type does not allow, or a call that
passes an argument of a wrong type.

```bash
esmeta tycheck                              # the bundled version of ECMA-262
esmeta tycheck -extract:target=origin/main  # the latest draft
```

## Reading the errors

Each error says what kind it is, where it is, and which type was expected and
which was found.

```
[ReturnTypeMismatch] Block[7379] return statement in TypedArrayLength (step 9, 10:14(534)-10:74(594))
- expected: Int[NonNeg]
- actual  : Int

[ParamTypeMismatch] Call[644] argument assignment to first parameter _x_ when Call[644] function call from BigIntBitwiseOp (step 5.c.i, 10:69(414)-10:98(443)) to BinaryAnd
- expected: Int[0, 1]
- actual  : Math
```

The first error says that step 9 of `TypedArrayLength` may return an integer
that is not known to be non-negative, while the algorithm is declared to return
a non-negative integer. The second one says that step 5.c.i of
`BigIntBitwiseOp` calls `BinaryAnd` with a mathematical value where 0 or 1 is
expected. `Block[7379]` and `Call[644]` are nodes of the
[control-flow graph](cfg.md).

The expected types come from the specification itself: the parameter types and
the return type written in the header of each algorithm (see
[Specification Extraction](extract.md#algorithms)).

## How it works

The type checker is a static analysis of the control-flow graph. It starts from
the algorithms whose parameter types are all declared precisely and computes the types of the
values at each step. Two points make it precise enough for the specification.

- **Refinement.** A condition refines the types in its branches. After
  "If _x_ is a String", _x_ is a String in the then-branch and is not a String
  in the else-branch. The same holds for the checks done by `?` and `!` on
  completion records.
- **Inference.** A type that the specification does not declare, or declares
  loosely, is inferred from how the algorithm is used.

## Ignoring known errors

Some reported errors are known, for example because the fix is still under
discussion. The `-tycheck:ignore` option takes a JSON file listing the
algorithms whose errors should be ignored, so that only new errors are
reported. This is how the type checker runs in the CI of the ECMA-262
repository
([workflow](https://github.com/tc39/ecma262/actions/workflows/esmeta-typecheck.yml)):

```bash
esmeta tycheck -status -extract:log -tycheck:log -tycheck:ignore=esmeta-ignore.json
```

With `-status`, the command exits with a failure status when an error remains,
or when an algorithm in the file no longer has an error, which makes the CI
fail. `-tycheck:update-ignore` rewrites the file with the names of the
algorithms that currently have errors.

## Logs

`esmeta tycheck -tycheck:log` writes the following files to `logs/analyze`.

| File            | Content                                                                    |
| --------------- | -------------------------------------------------------------------------- |
| `summary.yml`   | the version, the options, the number of errors, and how much was analyzed  |
| `errors`        | the type errors                                                            |
| `types`         | the declared and inferred types of each algorithm                          |

`-tycheck:detail-log` also writes `unreachable/` (the functions, nodes, and
returns that the analysis did not reach), `detailed-types` (the types at every
node), and other details.

## Options

| Option                     | Description                                                            |
| -------------------------- | ---------------------------------------------------------------------- |
| `-tycheck:target=`         | check only the algorithms whose names match a regular expression       |
| `-tycheck:ignore=`         | a JSON file listing the algorithms whose errors are ignored            |
| `-tycheck:update-ignore`   | update the JSON file given to `-tycheck:ignore`                        |
| `-tycheck:log`             | write logs                                                             |
| `-tycheck:detail-log`      | write logs with more details                                           |
| `-tycheck:repl`            | start a REPL to step through the analysis                              |
| `-tycheck:repl-continue`   | run the `continue` command when the REPL starts                        |
| `-tycheck:infer-guard`     | infer type guards automatically (default: on)                          |
| `-tycheck:effect`          | turn on the effect system (default: off)                               |

- [ASE 2021] J. Park et al. [JSTAR: JavaScript Specification Type Analyzer using
  Refinement](https://doi.org/10.1109/ASE51524.2021.9678781)
- [OOPSLA 2027] J. Kim et al. Precise Type Analysis on JavaScript Language
  Specifications via Generalized Occurrence Typing (to appear)
