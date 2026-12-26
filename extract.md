# Specification Extraction

ESMeta does not contain a hand-written model of JavaScript. Instead, it reads
[`spec.html`](https://github.com/tc39/ecma262/blob/main/spec.html), the source
of [ECMA-262](https://tc39.es/ecma262/), and extracts a _mechanized
specification_ from it. Every tool in ESMeta (the parser, the interpreter, the
type checker, the fuzzer, and the static analyzer) is generated from this
extracted specification. This page explains what is extracted and how.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "16px", "lineColor": "#64748b", "edgeLabelBackground": "#ffffff", "clusterBkg": "#f8fafc", "clusterBorder": "#cbd5e1"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 48}}}%%
flowchart TB
  html(["spec.html of ECMA-262"]):::src
  manual(["manuals written by hand"]):::src

  subgraph spec[" "]
    direction LR
    grammar("Grammar"):::part
    algo("Algorithms"):::part
    consts("Constants"):::part
    tables("Tables"):::part
    model("Type model"):::part
    intr("Intrinsics"):::part
  end

  html -- "emu-grammar" --> grammar
  html -- "emu-clause, emu-alg" --> algo
  html -- "emu-eqn" --> consts
  html -- "emu-table" --> tables
  manual --> model & intr

  algo -- "compile" --> ir("Intermediate representation (IR)"):::mid
  ir -- "build-cfg" --> cfg("Control-flow graph (CFG)"):::mid

  subgraph tools[" "]
    direction LR
    parser("Parser"):::tool
    interp("Interpreter"):::tool
    tycheck("Type checker"):::tool
    fuzzer("Fuzzer"):::tool
    analyzer("Static analyzer"):::tool
  end

  grammar --> parser
  cfg --> interp & tycheck & fuzzer & analyzer

  classDef src fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,color:#1f2937
  classDef part fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#1f2937
  classDef mid fill:#d1fae5,stroke:#059669,stroke-width:1.5px,color:#1f2937
  classDef tool fill:#ede9fe,stroke:#7c3aed,stroke-width:1.5px,color:#1f2937
  linkStyle default stroke:#64748b,stroke-width:1.5px
```

The yellow boxes are the inputs, the blue boxes are the parts of the extracted
specification, the green boxes are what the later phases build from it, and the
purple boxes are the generated tools.

Each blue or green box is a Scala object in ESMeta. The table below links its
type and the code that produces it.

| In the figure              | Scala type                                  | Produced by                                            |
| -------------------------- | ------------------------------------------- | ------------------------------------------------------ |
| Extracted specification    | [`spec.Spec`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/spec/Spec.scala)          | [`Extractor`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/extractor/Extractor.scala) (`extract`) |
| Grammar                    | [`spec.Grammar`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/spec/Grammar.scala)    | [`Extractor`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/extractor/Extractor.scala) |
| Algorithms                 | [`spec.Algorithm`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/spec/Algorithm.scala), steps in [`lang.Step`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/lang/Step.scala) | [`Extractor`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/extractor/Extractor.scala) with the [metalanguage parser](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/lang/util/Parser.scala) |
| Constants                  | [`spec.Constant`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/spec/Constant.scala)  | [`Extractor`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/extractor/Extractor.scala) |
| Tables                     | [`spec.Table`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/spec/Table.scala)        | [`Extractor`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/extractor/Extractor.scala) |
| Type model                 | [`ty.TyModel`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/ty/TyModel.scala)        | read from [`manuals/types`](https://github.com/es-meta/esmeta/tree/main/src/main/resources/manuals/types) |
| Intrinsics                 | [`es.builtin.Intrinsics`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/es/builtin/Intrinsics.scala) | read from [`manuals/intrinsics`](https://github.com/es-meta/esmeta/tree/main/src/main/resources/manuals/intrinsics) |
| Intermediate representation | [`ir.Program`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/ir/Program.scala)       | [`Compiler`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/compiler/Compiler.scala) (`compile`) |
| Control-flow graph         | [`cfg.CFG`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/cfg/CFG.scala)              | [`CFGBuilder`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/cfgbuilder/CFGBuilder.scala) (`build-cfg`) |

## Running the extractor

```bash
esmeta extract                             # the bundled version of ECMA-262
esmeta extract -extract:target=es2026      # a tag
esmeta extract -extract:target=origin/main # a branch (the latest draft)
esmeta extract -extract:target=828d35d     # a commit
esmeta extract -extract:log                # also write the results to logs/extract
```

The other phases (`compile`, `build-cfg`, `eval`, `tycheck`, ...) run the
extractor first, so you rarely need to run it alone. It is useful when you want
to see how well a version of ECMA-262 is understood.

| Option             | Description                                                  |
| ------------------ | ------------------------------------------------------------ |
| `-extract:target=` | the git tag, branch, or commit of ECMA-262 to read           |
| `-extract:log`     | write the extracted specification and statistics to the logs |
| `-extract:strict`  | fail when a step or a type cannot be understood              |
| `-extract:repl`    | start a REPL for the metalanguage parser                     |

## What is extracted

The result is a `Spec` object with the following parts.

| Part       | Source                                           |
| ---------- | ------------------------------------------------ |
| Grammar    | `<emu-grammar type="definition">` in `spec.html` |
| Algorithms | `<emu-alg>` with the enclosing `<emu-clause>`    |
| Constants  | `<emu-eqn aoid="...">`                           |
| Tables     | `<emu-table>`                                    |
| Type model | written by hand (see [below](#manual-parts))     |
| Intrinsics | written by hand (see [below](#manual-parts))     |

To see how many of each are extracted from a version of ECMA-262, run
`esmeta extract -extract:log` and read `logs/extract/summary`.

## Grammar

Each `<emu-grammar type="definition">` element is parsed into productions.
Elements marked as examples are skipped. The productions are divided into
lexical, numeric string, and syntactic productions. The productions in Annex B
are kept separately as extensions for web browsers. The JavaScript parser of
ESMeta is generated from this grammar.

## Algorithms

Each `<emu-alg>` element becomes one or more algorithms. An algorithm consists
of a _head_ and a _body_.

The **head** says what kind of algorithm it is, its name, its parameters, and
its return type. It is read from the enclosing `<emu-clause>` element: the kind
from its `type` attribute and the rest from its `<h1>` header.

| `type` attribute     | Kind                                           |
| -------------------- | ---------------------------------------------- |
| `abstract operation` | abstract operation                             |
| `numeric method`     | numeric method such as `Number::add`           |
| `sdo`                | syntax-directed operation                      |
| `concrete method`    | concrete method of a specification type        |
| `internal method`    | internal method of an object such as `[[Get]]` |
| anything else        | built-in function such as `Array.isArray`      |

The **body** is the list of steps. Each step is an English sentence written in
a restricted style, and it is parsed into a tree of the
[_metalanguage_](lang.md). The metalanguage keeps the sentence as it is
written: printing the tree gives the original step back. The meaning is given
in the next phase, where the compiler translates the tree into the
[intermediate representation](ir.md) (IR).

> The metalanguage itself (which sentences it covers and how each of them is
> represented) will be described in more detail in [Metalanguage](lang.md).

The following three examples show one algorithm of each common kind: how it is
written in `spec.html`, what the extractor reads, and the IR function that the
compiler produces from it.

### Example 1: an abstract operation

```html
<emu-clause id="sec-isextensible-o" type="abstract operation">
  <h1>
    IsExtensible (
      _O_: an Object,
    ): either a normal completion containing a Boolean or a throw completion
  </h1>
  <emu-alg>
    1. Return ? <emu-meta effects="user-code">_O_.[[IsExtensible]]()</emu-meta>.
  </emu-alg>
</emu-clause>
```

The extractor reads the head as an abstract operation named `IsExtensible` with
a parameter `_O_` of type `an Object`. It reads the only step as a _return_
step whose expression is a _return-if-abrupt_ (`?`) of an _invocation_ of
`[[IsExtensible]]` on the variable `_O_` with no arguments.

```
def IsExtensible(
  O: Record[Object],
): Normal[Boolean] | Throw = {
  call %0 = O.IsExtensible(O)
  assert (? %0: Completion)
  if (? %0: Abrupt) return %0
  else return %0
}
```

### Example 2: a syntax-directed operation

A syntax-directed operation is defined for the productions written right
before its steps. One `<emu-clause>` contains many pairs of productions and
steps:

```html
<emu-clause id="sec-static-semantics-boundnames" type="sdo">
  <h1>Static Semantics: BoundNames ( ): a List of Strings</h1>
  <emu-grammar>BindingIdentifier : Identifier</emu-grammar>
  <emu-alg>
    1. Return a List whose sole element is the StringValue of |Identifier|.
  </emu-alg>
  <emu-grammar>BindingIdentifier : `yield`</emu-grammar>
  <emu-alg>
    1. Return « *"yield"* ».
  </emu-alg>
  ...
  <emu-grammar>LexicalDeclaration : LetOrConst BindingList `;`</emu-grammar>
  <emu-alg>
    1. Return the BoundNames of |BindingList|.
  </emu-alg>
  ...
</emu-clause>
```

The extractor gives one algorithm for each alternative of the productions and
names it after the alternative: `BindingIdentifier[0,0].BoundNames` is for the
first alternative of `BindingIdentifier` (`Identifier`), and
`BindingIdentifier[1,0].BoundNames` for the second one (`` `yield` ``). The
second number tells which optional symbols of the alternative are present.

A nonterminal in a step, such as `|Identifier|` or `|BindingList|`, refers to a
child of the syntax tree node that the operation is applied to. The compiler
turns it into an index of `this`:

```
def <SYNTAX>:BindingIdentifier[0,0].BoundNames(
  this: Ast[BindingIdentifier[0]],
): List[String] = {
  sdo-call %0 = this[0]->StringValue()
  return (list [%0])
}

def <SYNTAX>:LexicalDeclaration[0,0].BoundNames(
  this: Ast[LexicalDeclaration[0]],
): List[String] = {
  sdo-call %0 = this[1]->BoundNames()
  return %0
}
```

### Example 3: a built-in function

A clause whose `type` attribute is none of the kinds above (here,
`built-in function`) is read as a built-in function. Its name and parameters
come from the header.

```html
<emu-clause id="sec-array.isarray" type="built-in function">
  <h1>Array.isArray ( _arg_ )</h1>
  <p>This function performs the following steps when called:</p>
  <emu-alg>
    1. Return ? IsArray(_arg_).
  </emu-alg>
</emu-clause>
```

Every built-in function is compiled to an IR function with the same three
parameters (the `this` value, the list of arguments, and NewTarget), and the
parameters in the header are taken from the list of arguments:

```
def <BUILTIN>:INTRINSICS.Array.isArray(
  this: ESValue,
  ArgumentsList: List[ESValue],
  NewTarget: Record[Constructor] | Undefined,
): Unknown = {
  let __args__ = (record)
  if (< 0 (sizeof ArgumentsList)) {
    pop arg < ArgumentsList
    expand __args__.arg
  } else let arg = undefined
  call %0 = clo<"IsArray">(arg)
  assert (? %0: Completion)
  if (? %0: Abrupt) return %0
  else return %0
}
```

A built-in function written for a template, such as the constructors of
`_TypedArray_`, gives one algorithm for each instance (`Int8Array`,
`Uint8Array`, ...).

### Steps that are not understood

The metalanguage parser is written by hand for the sentence patterns used in
ECMA-262. When a step does not match any pattern, it is not dropped: it is kept
as text in a special _yet_ step, and the rest of the algorithm is still
extracted. A yet step is compiled with a hand-written rule in `rule.json` if
there is one for the sentence. Otherwise, the interpreter fails only when the
execution reaches that step.

`logs/extract/summary` reports how many steps are understood and how many
algorithms have no yet step, and `logs/extract/yets.json` lists the steps that
are not understood.

## Reading the logs

`esmeta extract -extract:log` writes the following files to `logs/extract`.

| File               | Content                                                      |
| ------------------ | ------------------------------------------------------------ |
| `summary`          | the numbers of productions, algorithms, steps, and types     |
| `grammar`          | the extracted grammar                                        |
| `algos/`           | each algorithm printed back from its metalanguage tree       |
| `algos-json/`      | each algorithm as a JSON tree                                |
| `yets.json`        | the steps and types that are not understood                  |
| `yet-equal-algos/` | algorithms whose printed form differs from the original text |
| `stat/`            | how many times each kind of step, expression, condition, and reference is used |

`esmeta compile -compile:log` writes the IR functions shown above to
`logs/compile/func`.

## Manual parts

Some parts of the specification are written in prose rather than in a form that
can be extracted, so ESMeta keeps them by hand in
[`src/main/resources/manuals`](https://github.com/es-meta/esmeta/tree/main/src/main/resources/manuals).

| File or directory | Content                                                                |
| ----------------- | ---------------------------------------------------------------------- |
| `types`           | the type model: the fields and methods of each specification type      |
| `intrinsics`      | the intrinsic objects and their properties                             |
| `grammars/`       | grammars from other specifications that ECMA-262 refers to (ECMA-404)  |
| `algos/`          | algorithms that ECMA-262 does not write as steps (e.g. `RunJobs`)      |
| `funcs/`          | functions written directly in the intermediate representation          |
| `rule.json`       | compile rules for steps that the metalanguage does not cover yet       |
| `bugfix/`         | patches applied to `spec.html` of a specific version before extraction |

The algorithms of the memory model (for example, the sections on races and
tear-free reads) are not extracted yet.
