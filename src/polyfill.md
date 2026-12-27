# Polyfill Generator

`esmeta gen-poly` generates JavaScript polyfills of built-in functions directly
from their algorithms in ECMA-262. A polyfill is JavaScript code that provides
a built-in function on an engine that does not have it yet.

```bash
esmeta gen-poly                                       # all the supported built-ins
esmeta gen-poly -gen-poly:target='Array.prototype.*'  # the selected ones
```

The result is a package in `logs/polyfill/minipoly` (or the directory given by
`-gen-poly:out`): one file for each built-in, the abstract operations they use,
and an `index.js` that loads them. The generator currently covers the built-ins
of String, Array, Map, Set, Promise, WeakMap, and WeakSet.

## Example

```bash
esmeta gen-poly -gen-poly:target='Array.isArray' -gen-poly:out=poly
```

The algorithm of `Array.isArray` in ECMA-262 has one step, "Return ?
IsArray(_arg_)", and the generated `poly/Array.isArray.js` follows it:

```js
"use strict";

var AO__IsArray = require("./abstract/manual/IsArray");

if (!Array.isArray) {
  Object.defineProperty(Array, "isArray", {
    value: ({ isArray(arg) {
    return AO__IsArray(arg);
  }
   }).isArray,
    writable: true,
    enumerable: false,
    configurable: true,
  });
}
```

The function is installed only when the engine does not have it, with the
property attributes that ECMA-262 gives to a built-in function.

## How it works

Unlike the other tools, the polyfill generator does not use the control-flow
graph. It translates the steps in the [metalanguage](lang.md) into JavaScript
statements, so the generated code keeps the shape of the algorithm.

A step of the specification often cannot be written in JavaScript as it is,
because it works on values that exist only in the specification, such as
internal slots and completion records. An abstract operation of this kind is
provided as a runtime module written by hand (`abstract/manual/` in the
package).

With `-gen-poly:opt`, the generator first rewrites the steps with a set of
transformation rules, and links the optimized runtime operations that the
rules target.

## Options

| Option                        | Description                                                                 |
| ----------------------------- | --------------------------------------------------------------------------- |
| `-gen-poly:target=`           | the built-ins to generate, as globs separated by commas (default: all the supported ones) |
| `-gen-poly:out=`              | the output directory (default: `logs/polyfill/minipoly`)                    |
| `-gen-poly:opt`               | rewrite the steps with the bundled transformation rules                     |
| `-gen-poly:dsl-dir=`          | a directory of custom transformation rules (implies `-gen-poly:opt`)        |
| `-gen-poly:skip-unsupported`  | package an algorithm that cannot be translated yet as a stub that throws, instead of failing |
| `-gen-poly:log`               | write logs                                                                  |

- [ASE 2026] J. Kim et al. [MiniPoly: Automatic Extraction of Efficient JavaScript
  Polyfill from Language Specification](https://doi.org/10.1145/3832783.3837549)
