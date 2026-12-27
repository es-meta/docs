# JavaScript Interpreter

`esmeta eval` runs a JavaScript file by following the algorithms of ECMA-262.

```bash
echo 'let x; x ??= class {}; print(typeof x);' > example.js
esmeta eval example.js -silent
```

```
"function"
```

`print` is a function that ESMeta adds to the global object to show a value.
The `-silent` option hides everything but its output.

## The final state

Without `-silent`, `esmeta eval` also prints the final state of the execution:
the context it stopped in (the function and its local variables), the call
stack, the global variables, and the heap.

```
$ esmeta eval example.js
"function"
{
  filename: example.js
  context: {
    cursor: Func[44] @ RunJobs
    local-vars: {
      ...
```

The state is the state of the _specification_, not only of the JavaScript
program. Its variables are the variables of the algorithms of ECMA-262, and its
heap holds the specification values, such as Records, Lists, and execution
contexts, together with the JavaScript objects.

## Modules

By default, a file is run as a script. The `-eval:goal=Module` option runs it
as a module. A module imported with an `import` declaration or an `import()`
call is loaded from a file, resolved against the file that imports it.

```bash
echo 'export const message = "hello";' > lib.mjs
echo 'import { message } from "./lib.mjs"; print(message);' > main.mjs
esmeta eval main.mjs -eval:goal=Module -silent  # prints "hello"
```

## Options

| Option              | Description                                                           |
| ------------------- | --------------------------------------------------------------------- |
| `-eval:goal=`       | the goal symbol: `Script` (default) or `Module`                       |
| `-eval:timeout=`    | the time limit in seconds (default: no limit)                         |
| `-eval:tycheck`     | check the types of the specification values while running             |
| `-eval:log`         | write a log of the execution                                          |
| `-eval:detail-log`  | write a log with more details                                         |

## How it works

The interpreter does not implement JavaScript directly. It is an interpreter of
the [intermediate representation](ir.md) that the algorithms of ECMA-262 are
compiled to, and it runs them on the [control-flow graph](cfg.md). To run a
JavaScript program, it [parses](parser.md) the program and then executes the
algorithms that ECMA-262 defines for it, starting from the algorithm that runs
the pending jobs (`RunJobs`).

The host-defined parts that ECMA-262 leaves open, such as how a module is
loaded, are provided by ESMeta.

Because it follows the specification step by step, the interpreter is much
slower than a JavaScript engine. It is meant to be a reference that shows what
the specification says, not an engine for running real programs.

- [ASE 2020] J. Park et al. [JISET: JavaScript IR-based Semantics Extraction
  Toolchain](https://doi.org/10.1145/3324884.3416632)
