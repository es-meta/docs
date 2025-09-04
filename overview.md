# Overview of ESMeta

The goal of this document is to provide a comprehensive guide to
[ESMeta](https://github.com/es-meta/esmeta).

**ESMeta** stands for **E**CMAScript **S**pecification **Meta**language. This
framework extracts a mechanized specification from a given version of
ECMAScript/JavaScript specification ([ECMA-262](https://tc39.es/ecma262/)) and
automatically generates language-based tools.

![overview](./images/overview.jpg)

The above figure illustrates the overall architecture of ESMeta. The core of
ESMeta is a _specification extractor_ that extracts a mechanized specification
from the ([`spec.html`](https://github.com/tc39/ecma262/blob/main/spec.html))
file of ECMA-262. The extracted specification is represented in _metalanguage_
([`lang`](https://github.com/es-meta/esmeta/tree/main/src/main/scala/esmeta/lang)).
Then, it is compiled to an _intermediate representation_
([`ir`](https://github.com/es-meta/esmeta/tree/main/src/main/scala/esmeta/ir))
and converted to a control-flow graph
([`cfg`](https://github.com/es-meta/esmeta/tree/main/src/main/scala/esmeta/cfg))
to easily analyze and transform the specification. Then, various tools can be
generated from the mechanized specification.

ESMeta automatically generates the following tools from the ECMAScript
specification:

* [**JavaScript Parser**](./parser.md) - A parser that can parse JavaScript code
  into an Abstract Syntax Tree (AST) based on the grammar described in ECMA-262.

  - [ASE'20] J.Park et al. [JISET: JavaScript IR-based Semantics Extraction
    Toolchain](https://dl.acm.org/doi/10.1145/3324884.3416632)

* [**JavaScript Interpreter**](./interpreter.md) - An interpreter that can
  execute JavaScript code according to the semantics defined in ECMA-262. You
  can run JavaScript code online without any setup using the [ESMeta
  Playground](https://es-meta.github.io/playground).

  - [ASE'20] J. Park et al. [JISET: JavaScript IR-based Semantics Extraction
    Toolchain](https://doi.org/10.1145/3324884.3416632)
  - [FSE'25 Demo] M. Choe et al. [JSSpecVis: A JavaScript Language Specification
    Visualization Tool](https://doi.org/10.1145/3696630.3728579)

* [**Specification Type Checker**](./typechecker.md) - A type checker that can
  verify the types of expressions in ECMA-262 to detect type errors in the
  specification. It is used in the CI/CD pipeline of the ECMA-262 repository to
  ensure type safety using [GitHub
  Actions](https://github.com/tc39/ecma262/actions/workflows/esmeta-typecheck.yml).

  - [ASE'21] J. Park et al. [JSTAR: JavaScript Specification Type Analyzer using
    Refinement](https://doi.org/10.1109/ASE51524.2021.9678781)

* [**Fuzzer**](fuzzer.md) - ESMeta supports coverage-guided fuzzing for
  JavaScript engines/transpilers using specification coverage of the mechanized
  specification. It automatically generates JavaScript programs to maximize the
  coverage of the specification. In addition, it can inject assertions into the
  generated programs to check expected behaviors based on the specification. It
  can be used as a conformance test generator as well for
  [Test262](https://github.com/tc39/test262), the official conformance test
  suite for JavaScript.

  - [ICSE'21] J. Park et al. [JEST: N+1-version Differential Testing of Both
    JavaScript Engines and
    Specification](https://doi.org/10.1109/ICSE43902.2021.00015)
  - [PLDI'23] J. Park et al. [Feature-Sensitive Coverage for Conformance Testing
    of Programming Language Implementations](https://doi.org/10.1145/3591240)


* [**Static Analyzer**](analyzer.md) - ESMeta can generate a JavaScript static
  analyzer based on abstract interpretation from the mechanized specification
  with the concept of _meta-level static analysis_. While it is a
  proof-of-concept implementation, it can analyze JavaScript programs using new
  features of ECMAScript, such as optional chaining and nullish coalescing
  operators.

  - [FSE'22] J. Park et al. [Automatically Deriving JavaScript Static Analyzers
    from Specifications using Meta-Level Static
    Analysis](https://doi.org/10.1145/3540250.3549097)
