# Metalanguage

The algorithms of ECMA-262 are written in English, but with a fixed set of
sentence patterns. The _metalanguage_ of ESMeta is the syntax of those
patterns: the [extractor](extract.md) parses each step of an algorithm into a
tree of the metalanguage. It is defined in the
[`lang`](https://github.com/es-meta/esmeta/tree/main/src/main/scala/esmeta/lang)
package.

## Example

The only step of the abstract operation `IsExtensible` is the following.

```
1. Return ? _O_.[[IsExtensible]]().
```

It is parsed into this tree:

```
ReturnStep
└─ ReturnIfAbruptExpression (?)
   └─ invocation of a method
      ├─ Access: the field [[IsExtensible]] of
      │  └─ Variable: _O_
      └─ no arguments
```

`esmeta extract -extract:log` writes the tree of every algorithm as JSON to
`logs/extract/algos-json`.

## What a tree is made of

| Kind           | What it stands for                                   | Examples in ECMA-262                                         |
| -------------- | ---------------------------------------------------- | ------------------------------------------------------------ |
| **Step**       | one numbered step                                    | "Let _x_ be ...", "If ..., then", "Return ...", "Assert: ..." |
| **Expression** | something that gives a value                         | "? ToString(_x_)", "the length of _list_", "*true*"          |
| **Condition**  | something that is true or false                      | "_x_ is a String", "_x_ < _y_", "... and ..."                |
| **Reference**  | something that names a place holding a value         | "_x_", "_x_.[[Prototype]]", "the running execution context"  |
| **Type**       | a type written in prose                              | "a String", "a List of Strings", "an Object or *undefined*"  |
| **Block**      | the nested steps under a step                        | the sub-steps of an "If" or a "Repeat"                       |

## The tree keeps the sentence

A tree of the metalanguage records _what is written_, not what it means.
Printing a tree is meant to give the original sentence back
(`logs/extract/summary` reports for how many algorithms it does), and two sentences that mean
the same thing but are worded differently are different trees. For example,
"Prepend _x_ to _list_" and "Insert _x_ as the first element of _list_" are a
prepend step and an insert step, even though both put _x_ at the front of the
list.

The meaning is given in the next phase: the compiler translates each tree into
the [intermediate representation](ir.md). Keeping the two apart has two
benefits. First, the extractor can be checked on its own: an algorithm is read
correctly when printing its tree gives the text of ECMA-262. Second, tools that
work on the text of the specification, such as the
[polyfill generator](polyfill.md), can use the tree directly.

## Steps that are not understood

When a step does not match any pattern of the metalanguage, the extractor keeps
its text in a _yet_ step and goes on, so that one unknown sentence does not
make the whole algorithm unusable (see
[Specification Extraction](extract.md#steps-that-are-not-understood)).

`esmeta extract -extract:repl` starts a REPL in which you can type a step and
see whether it is parsed.

## Reference

The following pages list every node of the metalanguage. For each node, they
show its definition in ESMeta, sentences that are parsed into it, and the IR
that each sentence is compiled to.

- [Steps](lang-steps.md)
- [Expressions](lang-exprs.md)
- [Conditions](lang-conds.md)
- [References](lang-refs.md)

These pages are generated from the unit tests of ESMeta, so every sentence on
them is one that ESMeta is tested to parse, and every IR is the one it is
tested to produce. `logs/extract/stat` shows how many times each node is used
in a version of ECMA-262.
