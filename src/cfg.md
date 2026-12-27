# Control-Flow Graph

The last step of the pipeline turns each function of the
[intermediate representation](ir.md) into a _control-flow graph_ (CFG): its
instructions become nodes, and the order of execution becomes edges. The
[interpreter](interpreter.md), the [type checker](typecheck.md), and the
[fuzzer](testing.md) all work on this graph. It is defined in the
[`cfg`](https://github.com/es-meta/esmeta/tree/main/src/main/scala/esmeta/cfg)
package.

```bash
esmeta build-cfg -build-cfg:log   # write the graphs to logs/cfg/func
```

## Example

The IR function of the abstract operation `IsExtensible` is the following.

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

Its control-flow graph has five nodes.

```
147: def IsExtensible(O: Record[Object]): Normal[Boolean] | Throw {
  1587: call %0 = O.IsExtensible(O) -> 1588
  1588: assert (? %0: Completion) -> 1589
  1589: if (? %0: Abrupt) then 1590 else 1591
  1590: return %0
  1591: return %0
}
```

<div style="text-align:center">
<svg viewBox="0 0 500 276" width="100%" style="max-width: 500px" role="img" aria-label="The control-flow graph of IsExtensible: a call node, a block node, and a branch node whose then and else sides lead to two block nodes that return" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="15" fill="currentColor">
<defs><marker id="fig-cfg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>
<text x="250" y="16" text-anchor="middle"></text>
<rect x="110" y="12" width="280" height="34" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="250.0" y="34.0" text-anchor="middle" font-size="13" font-family="ui-monospace, Menlo, monospace">1587: call %0 = O.IsExtensible(O)</text>
<text x="402" y="34" text-anchor="start" font-size="12" opacity="0.75">Call</text>
<polyline points="250,46 250,70" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-cfg)"/>
<rect x="110" y="72" width="280" height="34" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="250.0" y="94.0" text-anchor="middle" font-size="13" font-family="ui-monospace, Menlo, monospace">1588: assert (? %0: Completion)</text>
<text x="402" y="94" text-anchor="start" font-size="12" opacity="0.75">Block</text>
<polyline points="250,106 250,130" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-cfg)"/>
<rect x="110" y="132" width="280" height="34" rx="17" fill="#2a408e"/>
<text x="250" y="154" text-anchor="middle" font-size="13" font-family="ui-monospace, Menlo, monospace" fill="#fff">1589: if (? %0: Abrupt)</text>
<text x="402" y="154" text-anchor="start" font-size="12" opacity="0.75">Branch</text>
<polyline points="190,166 190,186 120,186 120,212" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-cfg)"/>
<text x="112" y="182" text-anchor="end" font-size="12">then</text>
<polyline points="310,166 310,186 380,186 380,212" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-cfg)"/>
<text x="388" y="182" text-anchor="start" font-size="12">else</text>
<rect x="30" y="214" width="180" height="34" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="120.0" y="236.0" text-anchor="middle" font-size="13" font-family="ui-monospace, Menlo, monospace">1590: return %0</text>
<rect x="290" y="214" width="180" height="34" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="380.0" y="236.0" text-anchor="middle" font-size="13" font-family="ui-monospace, Menlo, monospace">1591: return %0</text>
<text x="120" y="266" text-anchor="middle" font-size="12" opacity="0.75">Block</text>
<text x="380" y="266" text-anchor="middle" font-size="12" opacity="0.75">Block</text>
</svg>
</div>

The number before the function is the id of the function, and the number
before each line is the id of the node. Function ids and node ids are each unique in the
whole program. Messages of the tools refer to them: for example, a type error at
`Call[1587]` is at the first node above.

## Nodes

There are three kinds of nodes. Each of them is printed as a line that starts
with its id.

```
func ::= id ":" "@main"? "def" kind name "(" param,* ")" ":" type "{" node* "}"

node ::=
    id ":" insts ("->" id)?               Block   instructions, then the next node
  | id ":" call ("->" id)?                Call    one call instruction, then the next node
  | id ":" "if" expr "then" id ("else" id)?
                                          Branch  condition of an if
  | id ":" "while" expr "then" id ("else" id)?
                                          Branch  condition of a loop

insts ::= inst | "{" inst* "}"
```

| Node       | Content                                               | Next node                      |
| ---------- | ----------------------------------------------------- | ------------------------------ |
| **Block**  | instructions that run one after another, with no call or branch among them | one, or none after a `return` |
| **Call**   | one `call` or `sdo-call` instruction                  | one                            |
| **Branch** | the condition of an `if` or a `while`                 | one for true and one for false |

The instructions and expressions are those of the
[intermediate representation](ir.md#syntax). A call is a node of its own so
that an analysis can connect it to the function it calls.

A loop is a branch node whose true side is the body, and the end of the body
leads back to the branch node:

```
30: def <AUX>:__APPEND_LIST__(to: List, from: List): List {
  206: {
    let i = 0
    let len = (sizeof from)
  } -> 207
  207: while (< i len) then 208 else 209
  208: {
    push to < from[i]
    i = (+ i 1)
  } -> 207
  209: return to
}
```

## Why a graph

The algorithms of ECMA-262 are structured text, and so are IR functions. A
graph is more convenient for the tools that follow.

- The interpreter keeps the node it is at as a cursor, which makes it easy to
  stop, resume, and step (see the [double debugger](debugger.md)).
- The type checker computes the types at each node and follows the edges until
  nothing changes.
- The fuzzer measures the coverage of the specification by the nodes and the
  branches that were executed.

## Options

| Option            | Description                                          |
| ----------------- | ---------------------------------------------------- |
| `-build-cfg:log`  | write the graphs as text to `logs/cfg`               |
| `-build-cfg:dot`  | write them in the DOT format of Graphviz             |
| `-build-cfg:pdf`  | write them in the DOT format and as PDF files        |
