# Intermediate Representation

The _intermediate representation_ (IR) is a small imperative language that
gives the meaning of the algorithms of ECMA-262. The compiler translates each
algorithm, whose steps are trees of the [metalanguage](lang.md), into one IR
function, plus one for each abstract closure in it. It is defined in the
[`ir`](https://github.com/es-meta/esmeta/tree/main/src/main/scala/esmeta/ir)
package.

```bash
esmeta compile -compile:log   # write the IR functions to logs/compile/func
```

## Example

The abstract operation `IsExtensible` has one step:

```
1. Return ? _O_.[[IsExtensible]]().
```

It is compiled to the following IR function.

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

The one step became four lines of IR, because the IR spells out what the
sentence leaves implicit.

- The types in the header are translated: "an Object" is `Record[Object]`, and
  "either a normal completion containing a Boolean or a throw completion" is
  `Normal[Boolean] | Throw`.
- Calling the internal method `[[IsExtensible]]` of _O_ passes _O_ itself as
  the first argument. The result goes to a temporary variable `%0`.
- `?` is the shorthand of ECMA-262 for ReturnIfAbrupt. It becomes a check
  `(? %0: Abrupt)` of whether the result is an abrupt completion, and a return
  of it when it is.

[Specification Extraction](extract.md#algorithms) shows the IR functions of a
syntax-directed operation and a built-in function, and the reference pages of
the [metalanguage](lang.md) show the IR that each kind of sentence is compiled
to.

## Syntax

The grammar below is the textual form of the IR, the one printed in the logs
and accepted by the IR parser. Each line gives a form, the Scala class that
represents it in
[`ir`](https://github.com/es-meta/esmeta/tree/main/src/main/scala/esmeta/ir),
and its meaning.

### Functions

```
program ::= func*

func    ::= "@main"? "def" kind name "(" param,* ")" (":" type)? "=" inst

kind    ::= ""                            abstract operation
          | "<NUM>:"                      numeric method
          | "<SYNTAX>:"                   syntax-directed operation
          | "<CONC>:"                     concrete method
          | "<INTERNAL>:"                 internal method
          | "<BUILTIN>:"                  built-in function
          | "<CLO>:"                      abstract closure
          | "<CONT>:"                     continuation
          | "<AUX>:"                      auxiliary function of ESMeta

param   ::= name "?"? ":" type            "?" marks an optional parameter
```

For example, `def <SYNTAX>:LexicalDeclaration[0,0].BoundNames(this: ...)` is
the function of a syntax-directed operation.

### Instructions

| `inst` | Class | Meaning |
| --- | --- | --- |
| `"let" name "=" expr` | `ILet` | define a local variable |
| `ref "=" expr` | `IAssign` | assign to a variable or a field |
| `"call" local "=" expr "(" expr,* ")"` | `ICall` | call a function value |
| `"sdo-call" local "=" expr "->" name "(" expr,* ")"` | `ISdoCall` | call a syntax-directed operation of a syntax tree |
| `"if" expr inst ("else" inst)?` | `IIf` | branch |
| `"while" expr inst` | `IWhile` | loop |
| `"return" expr` | `IReturn` | return a value |
| `"assert" expr` | `IAssert` | an assertion of the specification |
| `"push" elem ">" list` | `IPush` | put an element at the front of a list |
| `"push" list "<" elem` | `IPush` | put an element at the back of a list |
| `"pop" local "<" list` | `IPop` | take the first element out of a list |
| `"pop" list ">" local` | `IPop` | take the last element out of a list |
| `"expand" ref` | `IExpand` | add a field to a record, with the value `undefined` at first |
| `"delete" ref` | `IDelete` | remove a key from a map |
| `"print" expr` | `IPrint` | print a value |
| `"nop"` | `INop` | do nothing |
| `expr` | `IExpr` | evaluate an expression |
| `"{" inst* "}"` | `ISeq` | sequence |

```
let x = (+ y 1)
call %0 = clo<"ToObject">(x)
if (? %0: Abrupt) return %0
push list < x
```

### Expressions

| `expr` | Class | Meaning |
| --- | --- | --- |
| `ref` | `ERef` | the value of a reference |
| `"(" uop expr ")"` | `EUnary` | unary operator |
| `"(" bop expr expr ")"` | `EBinary` | binary operator |
| `"(" vop expr* ")"` | `EVariadic` | operator with any number of operands |
| `"(" mop expr* ")"` | `EMathOp` | mathematical function |
| `"(" cop expr ")"` | `EConvert` | conversion between kinds of numbers and strings |
| `"(" "exists" ref ")"` | `EExists` | whether a variable or a field exists |
| `"(" "typeof" expr ")"` | `ETypeOf` | the name of the type of an ECMAScript value, as a string such as `"Number"` |
| `"(" "instanceof" expr expr ")"` | `EInstanceOf` | whether a syntax tree is an instance of a nonterminal, or directly contains a terminal |
| `"(" "?" expr ":" type ")"` | `ETypeCheck` | whether a value has a type |
| `"(" "sizeof" expr ")"` | `ESizeOf` | the length of a list or a string, or the number of children of a syntax tree |
| `"(" "substring" expr expr expr? ")"` | `ESubstring` | a part of a string |
| `"(" "trim" ">" expr ")"` | `ETrim` | remove the white space at the start |
| `"(" "trim" expr "<" ")"` | `ETrim` | remove the white space at the end |
| `"clo<" string ("," "[" name,* "]")? ">"` | `EClo` | a closure of a function, with captured variables |
| `"cont<" string ">"` | `ECont` | a continuation |
| `"(" "record" ("[" name "]")? ("{" (string ":" expr),* "}")? ")"` | `ERecord` | a new record of a type |
| `"(" "map" "[" type "," type "]" ("{" (expr "->" expr),* "}")? ")"` | `EMap` | a new map |
| `"(" "list" "[" expr,* "]" ")"` | `EList` | a new list |
| `"(" "copy" expr ")"` | `ECopy` | a shallow copy |
| `"(" "keys" "-int"? expr ")"` | `EKeys` | the list of the keys of a record or a map (`-int`: only the integer keys, in ascending order) |
| `"(" "parse" expr expr ")"` | `EParse` | parse text with a grammar symbol |
| `"(" "grammar-symbol" "\|" name "\|" params ")"` | `EGrammarSymbol` | a grammar symbol |
| `"(" "source-text" expr ")"` | `ESourceText` | the source text of a syntax tree |
| `"\|" name "\|" params "<" int ">" ("(" expr?,* ")")?` | `ESyntactic` | a syntax tree of a syntactic production |
| `"\|" name "\|" "(" expr ")"` | `ELexical` | a syntax tree of a lexical production |
| `"(" "yet" string ")"` | `EYet` | a step that is not compiled |
| `"(" "random" ")"` | `ERandom` | a random number |
| `"(" "read-file" expr ")"` | `EReadFile` | the content of a file (for modules) |
| `"(" "resolve-path" expr expr ")"` | `EResolvePath a path resolved against another (for modules)` |  |
| `"(" "debug" expr ")"` | `EDebug` | print a value for debugging |

where `params` is an optional list of `T` and `F` in brackets, such as `[TF]`: the values of the grammar parameters of a nonterminal.

Operators are written in prefix form with parentheses, so `(+ x 1)` is
_x_ + 1. There are two kinds of equality: `(= x y)` is "_x_ is _y_" of
ECMA-262 (the same value, so `+0` and `-0` of Number differ and `NaN` is
`NaN`), and `(== x y)` is the numeric equality "_x_ = _y_" between two numbers
of the same kind. So _x_ ≠ _y_ is `(! (== x y))`.

```
uop ::= "-" | "!" | "~" | "abs" | "floor"
bop ::= "+" | "-" | "*" | "/" | "%" | "**"          arithmetic
      | "=" | "==" | "<"                            same value, numeric equality, less than
      | "&&" | "||" | "^^"                          logical
      | "&" | "|" | "^" | "<<" | ">>"               bitwise
vop ::= "min" | "max" | "concat"
mop ::= "[math:" name "]"                           e.g. [math:sqrt], [math:atan2]
cop ::= "[number]" | "[approx-number]" | "[bigInt]" | "[math]" | "[codeUnit]"
      | "[str" expr? "]"                            to a string, with an optional radix
```

### Literals

| `literal` | Class | Meaning |
| --- | --- | --- |
| `decimal` | `EMath` | mathematical value, e.g. 42, 0.5 |
| `"+INF" \| "-INF"` | `EInfinity` | mathematical infinity |
| `number "f"` | `ENumber` | Number, e.g. 1.0f, -0.0f |
| `"+NUM_INF" \| "-NUM_INF" \| "NaN"` | `ENumber` | infinities and NaN of Number |
| `integer "n"` | `EBigInt` | BigInt, e.g. 0n |
| `integer "cu"` | `ECodeUnit` | code unit |
| `string` | `EStr` | String |
| `"true" \| "false"` | `EBool` | Boolean |
| `"undefined"` | `EUndef` | undefined |
| `"null"` | `ENull` | null |
| `"~" name "~"` | `EEnum` | specification constant, e.g. ~empty~ |

The three kinds of numbers of ECMA-262 are kept apart: `1` is a mathematical
value, `1.0f` is a Number, and `1n` is a BigInt.

### References

| `ref` | Class | Meaning |
| --- | --- | --- |
| `name` | `Name` | local variable |
| `"%" int` | `Temp` | temporary variable made by the compiler |
| `"@" name` | `Global` | global variable, e.g. @EXECUTION_STACK |
| `ref "." name` | `Field` | field with a fixed name |
| `ref "[" expr "]"` | `Field` | field with a computed name, or a list element |

`x.Value` is the field `[[Value]]` of the record _x_, and `x.Value` is a
shorthand of `x["Value"]`.

### Types

A type is written as in the parameter and return types above, for example
`Boolean`, `Record[Object]`, `List[String]`, `Ast[BindingIdentifier[0]]`,
`Int[NonNeg]`, `Enum[~unused~]`, `ESValue` (any ECMAScript language value), and
`Unknown`. `Normal[T]`, `Throw`, and `Abrupt` are the types of completion
records, and `|` makes a union, as in `Normal[Boolean] | Throw`.

## Steps that are not compiled

A step that the metalanguage does not understand, or that the compiler has no
translation for, becomes a special _yet_ expression that holds the text of the
step. The program is still built, and the [interpreter](interpreter.md) fails
only when the execution reaches that expression (an assertion that contains
one is skipped). `logs/compile/yets` lists
them.

## Options

| Option                   | Description                                         |
| ------------------------ | --------------------------------------------------- |
| `-compile:log`           | write the IR functions to `logs/compile`            |
| `-compile:log-with-loc`  | write them with the locations in the specification  |
| `-compile:opt`           | turn on the optimization of the IR                  |
