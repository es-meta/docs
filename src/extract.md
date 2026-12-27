# Specification Extraction

ESMeta does not contain a hand-written model of JavaScript. Instead, it reads
[`spec.html`](https://github.com/tc39/ecma262/blob/main/spec.html), the source
of [ECMA-262](https://tc39.es/ecma262/), and extracts a _mechanized
specification_ from it. Every tool in ESMeta, such as the parser, the
interpreter, the type checker, and the fuzzer, is generated from this
extracted specification. This page explains what is extracted and how.

<div style="text-align:center">
<svg viewBox="0 0 806 316" width="100%" style="max-width: 806px" role="img" aria-label="spec.html is extracted into a specification made of a grammar, algorithms, constants, and tables, together with a type model and intrinsics written by hand. The algorithms are compiled to an IR program, from which a control-flow graph is built. The parser is generated from the grammar, and the interpreter, the type checker, and the fuzzer from the control-flow graph" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="15" fill="currentColor">
<defs><marker id="fig-extract" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>
<text x="44" y="91" text-anchor="middle" font-weight="bold">spec.html</text>
<text x="44" y="110" text-anchor="middle" font-size="12">ECMA-262</text>
<polyline points="84,95 104,95" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-extract)"/>
<rect x="106" y="72" width="82" height="46" rx="4" fill="#2a408e"/>
<text x="147.0" y="100.0" text-anchor="middle" font-size="14" font-family="ui-monospace, Menlo, monospace" fill="#fff">extract</text>
<polyline points="188,95 212,95" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-extract)"/>
<rect x="214" y="14" width="156" height="214" rx="4" fill="none" stroke="currentColor" stroke-width="1.2"/>
<text x="292" y="36" text-anchor="middle" font-weight="bold" font-size="14">Specification</text>
<rect x="226" y="56" width="132" height="22" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="292.0" y="72.0" text-anchor="middle" font-size="13">Grammar</text>
<rect x="226" y="84" width="132" height="22" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="292.0" y="100.0" text-anchor="middle" font-size="13">Algorithms</text>
<rect x="226" y="112" width="132" height="22" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="292.0" y="128.0" text-anchor="middle" font-size="13">Constants</text>
<rect x="226" y="140" width="132" height="22" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="292.0" y="156.0" text-anchor="middle" font-size="13">Tables</text>
<rect x="226" y="168" width="132" height="22" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="292.0" y="184.0" text-anchor="middle" font-size="13">Type model</text>
<rect x="226" y="196" width="132" height="22" rx="4" fill="none" stroke="currentColor" stroke-width="1"/>
<text x="292.0" y="212.0" text-anchor="middle" font-size="13">Intrinsics</text>
<text x="112" y="189" text-anchor="middle" font-weight="bold">manuals</text>
<text x="112" y="207" text-anchor="middle" font-size="12">written by hand</text>
<polyline points="166,193 212,193" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-extract)"/>
<polyline points="358,95 396,95" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-extract)"/>
<rect x="398" y="72" width="82" height="46" rx="4" fill="#2a408e"/>
<text x="439.0" y="100.0" text-anchor="middle" font-size="14" font-family="ui-monospace, Menlo, monospace" fill="#fff">compile</text>
<polyline points="480,95 516,95" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-extract)"/>
<text x="540" y="100" text-anchor="middle" font-weight="bold">IR</text>
<polyline points="564,95 598,95" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-extract)"/>
<rect x="600" y="72" width="92" height="46" rx="4" fill="#2a408e"/>
<text x="646.0" y="100.0" text-anchor="middle" font-size="14" font-family="ui-monospace, Menlo, monospace" fill="#fff">build-cfg</text>
<polyline points="692,95 714,95" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-extract)"/>
<text x="748" y="100" text-anchor="middle" font-weight="bold">CFG</text>
<text x="292" y="248" text-anchor="middle"></text>
<polyline points="292,228 292,268" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-extract)"/>
<text x="300" y="252" text-anchor="start" font-size="12">grammar</text>
<rect x="244" y="270" width="96" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="292.0" y="293.0" text-anchor="middle" font-weight="bold" font-size="13">Parser</text>
<polyline points="748,110 748,244" fill="none" stroke="currentColor" stroke-width="1.8"/>
<polyline points="540,244 748,244" fill="none" stroke="currentColor" stroke-width="1.8"/>
<polyline points="540,244 540,268" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-extract)"/>
<rect x="492" y="270" width="96" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="540.0" y="293.0" text-anchor="middle" font-weight="bold" font-size="13">Interpreter</text>
<polyline points="644,244 644,268" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-extract)"/>
<rect x="596" y="270" width="96" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="644.0" y="293.0" text-anchor="middle" font-weight="bold" font-size="13">Type checker</text>
<polyline points="748,244 748,268" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-extract)"/>
<rect x="700" y="270" width="96" height="36" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="748.0" y="293.0" text-anchor="middle" font-weight="bold" font-size="13">Fuzzer</text>
</svg>
</div>

A filled box is a phase of ESMeta, named after its command, and the rest is
what the phases read and produce. The specification consists of four parts
extracted from `spec.html` and two parts written by hand. Only the algorithms
go through the later phases: they are compiled to an intermediate
representation (IR), and a control-flow graph (CFG) is built from it. The
parser is generated from the grammar, and the other tools work on the CFG.

Each of these is a Scala object in ESMeta. The table below links its type and
the code that produces it.

| In the figure              | Scala type                                  | Produced by                                            |
| -------------------------- | ------------------------------------------- | ------------------------------------------------------ |
| Specification              | [`spec.Spec`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/spec/Spec.scala)          | [`Extractor`](https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/extractor/Extractor.scala) (`extract`) |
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

> [!NOTE]
> ESMeta is developed and tested against the version that the `ecma262` submodule
> points to (currently ES2026). Other versions can be extracted, but some steps
> may not be understood and the tools may behave differently, because the
> manually written parts are maintained only for that version.

| Option             | Description                                                  |
| ------------------ | ------------------------------------------------------------ |
| `-extract:target=` | the git tag, branch, or commit of ECMA-262 to read           |
| `-extract:log`     | write the extracted specification and statistics to the logs |
| `-extract:strict`  | fail when a step, a condition, or a type cannot be understood |
| `-extract:allowed-yets=` | a file of the ones that `-extract:strict` should allow  |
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
are kept separately as extensions for web browsers. The
[JavaScript parser](parser.md) of ESMeta is generated from this grammar.

## Algorithms

Each `<emu-alg>` element in an `<emu-clause>` becomes algorithms, usually
one. An algorithm consists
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
| `host-defined abstract operation`, `implementation-defined abstract operation` | abstract operation defined by the host |
| anything else        | usually a built-in function such as `Array.isArray` |

The **body** is the list of steps. Each step is an English sentence written in
a restricted style, and it is parsed into a tree of the
[_metalanguage_](lang.md). The metalanguage keeps the sentence as it is
written: printing the tree is meant to give the original step back. The meaning is given
in the next phase, where the compiler translates the tree into the
[intermediate representation](ir.md) (IR).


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
`built-in function`) is usually read as a built-in function. Its name and parameters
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
there is one for the sentence. Otherwise, the interpreter fails when the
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
| `yets.json`        | the steps, conditions, and types that are not understood     |
| `constants`        | the extracted constants                                      |
| `yet-equal-algos/` | algorithms whose printed form differs from the original text |
| `stat/`            | how many times each kind of step, expression, condition, and reference is used |

`esmeta compile -compile:log` writes the IR functions shown above to
`logs/compile/func` (see [Intermediate Representation](ir.md)).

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
