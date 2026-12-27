# JavaScript Parser

`esmeta parse` parses a JavaScript file with the grammar extracted from
ECMA-262 and prints its syntax tree.

```bash
echo 'var x = 1 + 2;' > example.js
esmeta parse example.js
```

```
|Script|<0>(1:1(0)-1:15(14) @ example.js)(
  |ScriptBody|<0>(1:1(0)-1:15(14) @ example.js)(
    |StatementList|[FFF]<0>(1:1(0)-1:15(14) @ example.js)(
      |StatementListItem|[FFF]<0>(1:1(0)-1:15(14) @ example.js)(
        |Statement|[FFF]<1>(1:1(0)-1:15(14) @ example.js)(
          |VariableStatement|[FF]<0>(1:1(0)-1:15(14) @ example.js)(
            ...
```

## Reading the syntax tree

The tree follows the productions of ECMA-262 exactly, so it is a _concrete_
syntax tree: every nonterminal on the path appears as a node. Each node is
printed in the following form.

```
|Statement|[FFF]<1>(1:1(0)-1:15(14) @ example.js)( ... )
```

| Part                     | Meaning                                                             |
| ------------------------ | ------------------------------------------------------------------- |
| `\|Statement\|`          | the nonterminal                                                     |
| `[FFF]`                  | the values of its grammar parameters (here `Yield`, `Await`, `Return`), `T` or `F` |
| `<1>`                    | the index of the alternative of its production, from 0              |
| `1:1(0)-1:15(14)`        | where it starts and ends, as `line:column(offset)`                  |
| `( ... )`                | its children; a missing optional child is printed as `<none>`       |

A node for a lexical nonterminal has the matched text in place of the children:

```
|IdentifierName \ (ReservedWord)|(x)(1:5(4)-1:6(5) @ example.js)
```

The alternative index is the one used in the names of syntax-directed
operations: an algorithm named `VariableStatement[0,0].Evaluation` is the
`Evaluation` for a `VariableStatement` node of alternative 0 (see
[Specification Extraction](extract.md#example-2-a-syntax-directed-operation)).

## Options

| Option              | Description                                             |
| ------------------- | ------------------------------------------------------- |
| `-parse:goal=`      | the goal symbol: `Script` (default) or `Module`         |
| `-parse:debug`      | turn on the debugging mode of the parser                |

```bash
esmeta parse lib.mjs -parse:goal=Module
```

## How it is generated

The parser is not written by hand. The extractor reads the productions in the
`<emu-grammar>` elements of `spec.html`, and ESMeta builds a parser for them at
run time. It handles the parts of the grammar that are hard for an ordinary
parser generator, such as parameterized productions, lookahead restrictions,
`[no LineTerminator here]`, and automatic semicolon insertion. When a new
version of ECMA-262 changes the syntax, the parser for that version follows the
change.

- [ASE 2020] J. Park et al. [JISET: JavaScript IR-based Semantics Extraction
  Toolchain](https://doi.org/10.1145/3324884.3416632)
