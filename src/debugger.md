# Double Debugger and Visualizer

Two tools let you explore the mechanized specification interactively.

## ECMAScript Double Debugger

The double debugger extends the [interpreter](interpreter.md) to show how a
JavaScript program runs according to ECMA-262. It is called _double_ because it
steps through two programs at once: the JavaScript program and the algorithms
of the specification that execute it.

![The Double Debugger stopped at the first step of ApplyStringOrNumericBinaryOperator while running a JavaScript program, with the call stack of the specification](images/debugger.png)

The JavaScript program is on the left, the algorithm of ECMA-262 that is
running is in the middle, and the state is on the right.

It supports the following.

- **Stepping in the specification**: step into, over, and out of the steps of
  the algorithms of ECMA-262, and also _backward_ (step back, back over, and
  back out), continue to the next breakpoint, and rewind to the previous one.
- **Stepping in the JavaScript program**: step by syntax tree node or by
  statement, and step over and out.
- **Stepping in the IR**: step into, over, and out of the instructions that
  the steps are compiled to.
- **Breakpoints** on the steps of an algorithm of the specification, given
  by the name of the algorithm and the step. A breakpoint can be turned on
  and off without removing it.
- **Inspection** of the call stack of the specification, its variables, and
  the heap at the current step.
- **Back to provenance**: go back to the step that created a selected
  specification value, such as a Record.

The debugger is available online in the
[ESMeta Playground](https://es-meta.github.io/playground/), and it needs no
installation.

`esmeta web` starts the web server of the debugger on your machine.

| Option        | Description                                                                   |
| ------------- | ----------------------------------------------------------------------------- |
| `-web:host=`  | the host of the server (default: the `ESMETA_HOST` variable, or `localhost`)  |
| `-web:port=`  | the port of the server (default: `8080`)                                      |

## ECMA Visualizer

[ECMA Visualizer](https://chromewebstore.google.com/detail/nlfpedidieegejndiikebcgclhggaocd)
is a Chrome extension that shows information collected by ESMeta next to the
web page of ECMA-262.

- a minimal JavaScript program that reaches a selected step or branch of an
  algorithm
- the conformance tests of Test262 that pass through the selected steps
- filtering of the programs by call path
- one-click debugging that resumes from the selected step in the double
  debugger

A short [introduction video](https://youtu.be/4XMjJPNmuBM) shows both tools.

- [FSE 2025 Demo] M. Choe et al. [JSSpecVis: A JavaScript Language Specification
  Visualization Tool](https://doi.org/10.1145/3696630.3728579)
