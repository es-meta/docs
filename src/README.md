# Introduction

[ESMeta](https://github.com/es-meta/esmeta) (**E**CMAScript **S**pecification
**Meta**language) extracts a mechanized specification from
[ECMA-262](https://tc39.es/ecma262/), the language specification of JavaScript
(formally ECMAScript), and generates language tools from it. ESMeta is written
in Scala and is open source under the BSD-3-Clause license.

This documentation has three parts.

**Getting Started** explains what ESMeta is and how to run it.

- [Overview](overview.md)
- [Installation](install.md)
- [Quick Start](start.md)
- [Commands](commands.md)

**Tools** explains each tool that ESMeta generates from the specification.

- [JavaScript Parser](parser.md)
- [JavaScript Interpreter](interpreter.md)
- [Double Debugger and Visualizer](debugger.md)
- [Specification Type Checker](typecheck.md)
- [Conformance Testing](testing.md)
- [Polyfill Generator](polyfill.md)

**Internals** explains how the specification is read and represented.

- [Specification Extraction](extract.md)
- [Metalanguage](lang.md)
- [Intermediate Representation](ir.md)
- [Control-Flow Graph](cfg.md)

The papers behind ESMeta are listed on the
[ESMeta website](https://es-meta.github.io/#publications).
