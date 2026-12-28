# Overview

**ESMeta** stands for **E**CMAScript **S**pecification **Meta**language. It
reads a version of the JavaScript language specification
([ECMA-262](https://tc39.es/ecma262/)), extracts a _mechanized specification_
from it, and generates language tools from the mechanized specification.

<div style="text-align:center">
<svg viewBox="0 0 712 230" width="100%" style="max-width: 712px" role="img" aria-label="The specification extractor reads spec.html of ECMA-262 and gives a mechanized specification, from which a parser, an interpreter, a double debugger, a type checker, a test synthesizer, and a polyfill generator are generated" xmlns="http://www.w3.org/2000/svg" font-family="sans-serif" font-size="15" fill="currentColor">
<defs><marker id="fig-overview" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>
<text x="52" y="111" text-anchor="middle" font-weight="bold">ECMA-262</text>
<text x="52" y="130" text-anchor="middle" font-size="12" font-family="ui-monospace, Menlo, monospace">spec.html</text>
<polyline points="98,115 122,115" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-overview)"/>
<rect x="124" y="89" width="136" height="52" rx="4" fill="#2a408e"/>
<text x="192.0" y="110.5" text-anchor="middle" fill="#fff">Specification</text>
<text x="192.0" y="129.5" text-anchor="middle" fill="#fff">extractor</text>
<polyline points="260,115 284,115" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-overview)"/>
<text x="348" y="111" text-anchor="middle" font-weight="bold">Mechanized</text>
<text x="348" y="130" text-anchor="middle" font-weight="bold">specification</text>
<polyline points="412,115 440,115" fill="none" stroke="currentColor" stroke-width="1.8"/>
<polyline points="440,25 440,205" fill="none" stroke="currentColor" stroke-width="1.8"/>
<polyline points="440,25 466,25" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-overview)"/>
<rect x="468" y="10" width="236" height="30" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="586.0" y="30.0" text-anchor="middle" font-size="14">JavaScript parser</text>
<polyline points="440,61 466,61" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-overview)"/>
<rect x="468" y="46" width="236" height="30" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="586.0" y="66.0" text-anchor="middle" font-size="14">JavaScript interpreter</text>
<polyline points="440,97 466,97" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-overview)"/>
<rect x="468" y="82" width="236" height="30" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="586.0" y="102.0" text-anchor="middle" font-size="14">Double debugger</text>
<polyline points="440,133 466,133" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-overview)"/>
<rect x="468" y="118" width="236" height="30" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="586.0" y="138.0" text-anchor="middle" font-size="14">Specification type checker</text>
<polyline points="440,169 466,169" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-overview)"/>
<rect x="468" y="154" width="236" height="30" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="586.0" y="174.0" text-anchor="middle" font-size="14">Conformance test synthesizer</text>
<polyline points="440,205 466,205" fill="none" stroke="currentColor" stroke-width="1.8" marker-end="url(#fig-overview)"/>
<rect x="468" y="190" width="236" height="30" rx="4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="586.0" y="210.0" text-anchor="middle" font-size="14">Polyfill generator</text>
</svg>
</div>

ECMA-262 is written in English, but in a restricted style: its algorithms are
numbered steps that use a fixed set of sentence patterns. ESMeta takes advantage
of this. The _specification extractor_ reads
[`spec.html`](https://github.com/tc39/ecma262/blob/main/spec.html), the source
of ECMA-262, and represents each step in a
[_metalanguage_](lang.md). The steps are then compiled to an
[_intermediate representation_](ir.md) (IR) and converted to a
[_control-flow graph_](cfg.md) (CFG), which is easy to execute, analyze, and
transform. [Specification Extraction](extract.md) explains this pipeline in
detail.

Because the tools are generated from the specification, they follow a new
version of ECMA-262 without being rewritten: point ESMeta to another version,
and the tools for that version are generated.

## Tools

- [**JavaScript Parser**](parser.md) parses JavaScript code into a syntax tree
  with the grammar of ECMA-262.

  - [ASE 2020] J. Park et al. [JISET: JavaScript IR-based Semantics Extraction
    Toolchain](https://doi.org/10.1145/3324884.3416632)

- [**JavaScript Interpreter**](interpreter.md) executes JavaScript code by
  following the algorithms of ECMA-262.

  - [ASE 2020] J. Park et al. [JISET: JavaScript IR-based Semantics Extraction
    Toolchain](https://doi.org/10.1145/3324884.3416632)

- [**Double Debugger and Visualizer**](debugger.md) show how a JavaScript
  program runs according to ECMA-262, step by step in both the program and the
  specification. The debugger runs online in the
  [ESMeta Playground](https://es-meta.github.io/playground/) without any setup.

  - [FSE 2025 Demo] M. Choe et al. [JSSpecVis: A JavaScript Language
    Specification Visualization
    Tool](https://doi.org/10.1145/3696630.3728579)

- [**Specification Type Checker**](typecheck.md) checks the types in the
  algorithms of ECMA-262 and reports type errors in the specification. It runs
  in the CI of the ECMA-262 repository with
  [GitHub Actions](https://github.com/tc39/ecma262/actions/workflows/esmeta-typecheck.yml).

  - [ASE 2021] J. Park et al. [JSTAR: JavaScript Specification Type Analyzer
    using Refinement](https://doi.org/10.1109/ASE51524.2021.9678781)
  - [OOPSLA 2027] J. Kim et al. Precise Type Analysis on JavaScript Language
    Specifications via Generalized Occurrence Typing (to appear)

- [**Conformance Testing**](testing.md) runs
  [Test262](https://github.com/tc39/test262), the official conformance test
  suite, against the specification, and synthesizes new conformance tests by
  fuzzing with the coverage of the specification.

  - [ICSE 2021] J. Park et al. [JEST: N+1-version Differential Testing of Both
    JavaScript Engines and
    Specification](https://doi.org/10.1109/ICSE43902.2021.00015)
  - [PLDI 2023] J. Park et al. [Feature-Sensitive Coverage for Conformance
    Testing of Programming Language
    Implementations](https://doi.org/10.1145/3591240)
  - [TOSEM 2026] K. Lee et al. [Selective Feature-Sensitive Coverage for
    Conformance Testing of Programming
    Languages](https://doi.org/10.1145/3808231)

- [**Polyfill Generator**](polyfill.md) generates JavaScript polyfills of
  built-in functions from their algorithms in ECMA-262.

  - [ASE 2026] J. Kim et al. [MiniPoly: Automatic Extraction of Efficient
    JavaScript Polyfill from Language
    Specification](https://doi.org/10.1145/3832783.3837549)

> [!NOTE]
> ESMeta also had a JavaScript static analyzer derived from the specification
> ([ESEC/FSE 2022](https://doi.org/10.1145/3540250.3549097)). It is temporarily
> removed and will be re-introduced in a future version.

The design of ESMeta as a whole, and how it is used in the development of
JavaScript, is described in the following article.

- [CACM 2024] S. Ryu and J. Park. [JavaScript Language Design and
  Implementation in Tandem](https://doi.org/10.1145/3624723)

All the publications are listed on the
[ESMeta website](https://es-meta.github.io/#publications).
