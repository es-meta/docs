#!/usr/bin/env python3
"""Generates the metalanguage reference pages (src/lang-*.md) from ESMeta.

Every example comes from the unit tests of ESMeta: `StringifyTinyTest` checks
that a node is parsed from (and printed back to) a sentence, and
`CompileTinyTest` checks the IR that the node is compiled to. So the sentences
and the IR on the pages are exactly what the tests of ESMeta verify.

The description of each node is written by hand in tools/lang-desc.tsv.

    ESMETA_HOME=<path to ESMeta> python3 tools/gen-lang-ref.py
"""
import os, re, sys

HOME = os.environ.get("ESMETA_HOME") or sys.exit("ESMETA_HOME is not set")
MAIN = f"{HOME}/src/main/scala/esmeta/lang"
TEST = f"{HOME}/src/test/scala/esmeta"
URL = "https://github.com/es-meta/esmeta/blob/main/src/main/scala/esmeta/lang"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src")

PAGES = [
    ("Step", "lang-steps.md", "Steps",
     "A step is one numbered line of an algorithm. The compiler turns a step into IR instructions."),
    ("Expression", "lang-exprs.md", "Expressions",
     "An expression is a part of a step that gives a value. The IR column shows the expression in a step `Let _x_ be <expression>.`, so the instructions before the last `let` are what the expression needs to compute its value."),
    ("Condition", "lang-conds.md", "Conditions",
     "A condition is a part of a step that is true or false. The IR column shows the condition in a step `Assert: <condition>.`, so the expression after `assert` is the compiled condition."),
    ("Reference", "lang-refs.md", "References",
     "A reference names a place that holds a value. The IR column shows the reference in a step `Let _x_ be <reference>.`."),
]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def nodes(kind):
    """Top-level case classes of a file: (name, comment, signature, line)."""
    src = read(f"{MAIN}/{kind}.scala")
    lines = src.split("\n")
    out = []
    for i, line in enumerate(lines):
        m = re.match(r"case class (\w+)", line)
        if not m:
            continue
        j, depth, sig = i, 0, []
        while True:  # up to the end of the parameter list
            sig.append(lines[j])
            depth += lines[j].count("(") - lines[j].count(")")
            if depth <= 0:
                break
            j += 1
        k, comment = i - 1, []
        while k >= 0 and lines[k].startswith("//"):
            comment.insert(0, lines[k][2:].strip())
            k -= 1
        signature = "\n".join(sig)
        signature = re.sub(r"\s*\{\s*$", "", signature)
        out.append((m.group(1), " ".join(comment), signature, i + 1))
    return out


ENTRY = re.compile(
    r'(?:toBlockStep\((\w+)\)|(\w+))\s*->\s*\(?\s*'
    r'(?:"""(.*?)"""(\.stripMargin)?|"((?:[^"\\]|\\.)*)")',
    re.S,
)


def entries(path):
    """`name -> "text"` pairs of a test file, in order."""
    out = {}
    for m in ENTRY.finditer(read(path)):
        name = m.group(1) or m.group(2)
        if m.group(3) is not None:
            text = m.group(3)
            if m.group(4):
                text = "\n".join(re.sub(r"^\s*\|", "", l) for l in text.split("\n"))
        else:
            text = re.sub(r"\\(.)", r"\1", m.group(5))
        out.setdefault(name, text.strip("\n"))
    return out


def examples(names):
    """Maps a node name to the test values built with it."""
    src = read(f"{TEST}/lang/LangTest.scala")
    defs = re.findall(r"lazy val (\w+)(?:\s*:\s*[\w.\[\]]+)?\s*=(.*?)(?=\n\s*(?:lazy val|import|//|def |\}))", src, re.S)
    owner, order = {}, []
    for name, body in defs:
        order.append(name)
        tokens = re.findall(r"\b[A-Za-z_]\w*\b", body)
        for t in tokens:
            if t in names:
                owner[name] = t
                break
            if t in owner:  # an alias or a wrapper of another value
                owner[name] = owner[t]
                break
    out = {}
    for name in order:
        if name in owner:
            out.setdefault(owner[name], []).append(name)
    return out


def code(text):
    return "`" + text.replace("|", "\\|") + "`" if "`" not in text else "<code>" + (
        text.replace("&", "&amp;").replace("<", "&lt;").replace("|", "\\|")) + "</code>"


def descriptions():
    """Hand-written descriptions of the nodes (tools/lang-desc.tsv)."""
    out = {}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lang-desc.tsv")
    for line in read(path).split("\n"):
        if line and not line.startswith("#"):
            name, desc = line.split("\t", 1)
            out[name] = desc
    return out


def main():
    descs = descriptions()
    sentences = entries(f"{TEST}/lang/StringifyTinyTest.scala")
    irs = entries(f"{TEST}/compiler/CompileTinyTest.scala")
    every = {kind: nodes(kind) for kind, _, _, _ in PAGES}
    # the node of a test value is decided among the nodes of all kinds, so that
    # a step is never listed under the expression it contains
    exs = examples({n[0] for ns in every.values() for n in ns})
    for kind, fname, title, intro in PAGES:
        ns = every[kind]
        md = [f"# {title}", "", f"<!-- generated by tools/gen-lang-ref.py: do not edit by hand -->", "", intro, "",
              "For each node, this page shows its definition in ESMeta, sentences of the form used in ECMA-262 that are parsed into it, and the IR that each sentence is compiled to. The examples are the ones checked by the unit tests of ESMeta. Variables are all written as `_x_` to keep them short.", ""]
        for name, comment, sig, line in ns:
            md += [f"## {name}", ""]
            if name not in descs:
                print("no description:", name, file=sys.stderr)
            md += [descs.get(name, ""), "", "```scala", sig, "```", "",
                   f"[Source]({URL}/{kind}.scala#L{line})", ""]
            rows, blocks = [], []
            for ex in exs.get(name, []):
                s, ir = sentences.get(ex), irs.get(ex)
                if s is None:
                    continue
                if kind == "Step" and "\n" not in s:
                    s = s[0].upper() + s[1:]
                if "\n" in s or (ir and "\n" in ir) or len(s) > 90:
                    blocks.append((s, ir))
                else:
                    rows.append((s, ir))
            if rows:
                md += ["| Sentence | IR |", "| --- | --- |"]
                md += [f"| {code(s)} | {code(ir) if ir else ''} |" for s, ir in rows]
                md.append("")
            for s, ir in blocks:
                md += ["```", s, "```", ""]
                if ir:
                    md += ["is compiled to", "", "```", ir, "```", ""]
            if not rows and not blocks:
                md += ["_No example in the tests._", ""]
        with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
            f.write("\n".join(md).rstrip() + "\n")
        print(fname, len(ns), "nodes")


main()
