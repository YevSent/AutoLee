"""Build the interactive manual page and its markdown twin from one source (stdlib only).

Usage:
  python3 -I build_site.py <steps.json> <model_dir> <out_dir> --repo <repo_root>
                           [--template <viewer.html>] [--md] [--check]

  steps.json   content source (references/step-schema.md)
  model_dir    holds model-meta.json + model.bin from build_model.py
  out_dir      receives index.html + model.js (served as-is, e.g. by GitHub Pages)
  --md         also write the markdown twin to steps.json "markdown.out" (repo-relative)
  --check      write nothing; fail if a ref, inline link, anchor, svg, diagram or mover pattern is broken,
               or if the page/markdown (or --md-out) differ from what the source generates
  --compare F  report step text, bold and links that differ from F, the hand-written doc being replaced
"""
import argparse
import base64
import difflib
import gzip
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_TEMPLATE = os.path.join(HERE, "..", "src", "viewer.html")


def slug(t: str) -> str:
    """GitHub heading anchor."""
    t = re.sub(r"[^a-z0-9 \-]", "", t.lower().strip())
    return t.replace(" ", "-")


def step_anchor(num: str, title: str) -> str:
    return f"step-{num.replace('.', '')}-{slug(title)}"


def heading_anchors(md_path: str) -> set:
    out, seen = set(), {}
    in_code = False
    with open(md_path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("```"):
                in_code = not in_code
            if in_code:
                continue
            m = re.match(r"^#{1,6}\s+(.*?)\s*$", line)
            if m:
                text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m.group(1))  # [text](url) -> text
                a = slug(text)
                n = seen.get(a, 0)
                seen[a] = n + 1
                out.add(a if n == 0 else f"{a}-{n}")
    return out


def html_to_md(s: str, link=lambda h: h) -> str:
    s = re.sub(r"</?b>|</?strong>", "**", s)
    s = re.sub(r"</?i>|</?em>", "*", s)
    s = re.sub(r"<code>(.*?)</code>", r"`\1`", s)
    s = re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', lambda m: f"[{m.group(2)}]({link(m.group(1))})", s)
    return re.sub(r"<[^>]+>", "", s)


def web_only(x) -> bool:
    """Items marked {"on": "web"} appear on the page only (e.g. "tick it off here")."""
    return isinstance(x, dict) and x.get("on") == "web"


# ---------------------------------------------------------------- movers (same rules as the viewer)
def expand_movers(steps: list, parts: list) -> list:
    out = []
    for s in steps:
        ms = []
        for m in s.get("movers", []):
            pats = [re.compile("^" + re.escape(x).replace(r"\*", "[^@]*") + "$") for x in m["ids"].split("|")]
            hits = [p for p in parts if any(r.match(p.get("variantOf") or p["id"]) for r in pats)]
            ms.append((m["ids"], hits))
        out.append(ms)
    return out


# ---------------------------------------------------------------- markdown
class Md:
    def __init__(self, data: dict, repo: str, md_path: str, parts: list):
        self.d, self.repo, self.md_dir, self.parts = data, repo, os.path.dirname(os.path.join(repo, md_path)), parts
        self.opts = {o["key"]: o for o in data.get("options", [])}
        self.states = {"unplugged": {"label": "Unplugged", "md": "🔌"}, "live": {"label": "Live", "md": "⚡"},
                       "usb": {"label": "USB only", "md": "💻"}, "mains": {"label": "Mains", "md": "⚠️"}, **data.get("states", {})}

    def h(self, s: str) -> str:
        return html_to_md(s, self.link)

    def link(self, path: str) -> str:
        if re.match(r"https?:|mailto:|#", path):
            return path
        p, _, frag = path.partition("#")
        rel = os.path.relpath(os.path.join(self.repo, p), self.md_dir).replace(os.sep, "/")
        return rel + (f"#{frag}" if frag else "")

    def cond_label(self, c: str) -> str:
        parts = []
        for t in c.split("&"):
            neg = "!=" in t
            k, v = [x.strip() for x in t.split("!=" if neg else "=")]
            o = self.opts.get(k, {"label": k, "values": []})
            vl = dict((str(a), b) for a, b in o.get("values", [])).get(v, v)
            parts.append(f"{o['label']}: {'not ' if neg else ''}{vl}")
        return "; ".join(parts)

    def item(self, x) -> str:
        if isinstance(x, str):
            return self.h(x)
        t = self.h(x["t"])
        return f"*({self.cond_label(x['if'])})* {t}" if x.get("if") else t

    def table(self, head: list, rows: list, prefix: str = "") -> list:
        lines = [prefix + "| " + " | ".join(self.h(h) for h in head) + " |", prefix + "|" + "---|" * len(head)]
        for r in rows:
            if web_only(r):
                continue
            cells = r if isinstance(r, list) else r["cells"]
            cells = [self.h(c) for c in cells]
            if not isinstance(r, list) and r.get("if"):
                cells[0] = f"*({self.cond_label(r['if'])})* " + cells[0]
            lines.append(prefix + "| " + " | ".join(cells) + " |")
        return lines

    def diagram(self, s: dict) -> list:
        D, m = self.d["diagrams"][s["map"]["diagram"]], s["map"]
        L = ["```mermaid", "flowchart TB"]
        for nid, (label, _, _) in D["nodes"].items():
            L.append(f'  {nid}["{label}"]')
        styles = []
        for i, e in enumerate(D["edges"]):
            eid, label = e[0], e[1]
            a, b = e[6], e[7]
            if len(e) > 8 and e[8]:   # option-dependent wire: drawn only when the condition holds on the page
                label = f"{label} ({self.cond_label(e[8])})"
            L.append(f'  {a} -->|"{label}"| {b}')
            st = "new" if eid in m.get("new", []) else "done" if eid in m.get("done", []) else "todo"
            styles.append((i, st))
        L += ["  classDef done fill:#d3f9d8,stroke:#2f9e44,color:#0b3d17",
              "  classDef new fill:#ffe8cc,stroke:#e8590c,stroke-width:3px,color:#5c2400",
              "  classDef todo fill:#f8f9fa,stroke:#adb5bd,stroke-dasharray:4 3,color:#868e96"]
        nodes = m.get("nodes", {})
        for st in ("new", "done"):
            if nodes.get(st):
                L.append(f"  class {','.join(nodes[st])} {st}")
        rest = [n for n in D["nodes"] if n not in nodes.get("new", []) + nodes.get("done", [])]
        if rest:
            L.append(f"  class {','.join(rest)} todo")
        style = {"new": "stroke:#e8590c,stroke-width:3px", "done": "stroke:#2f9e44,stroke-width:2px", "todo": "stroke:#adb5bd,stroke-dasharray:4 3"}
        for st in ("new", "done", "todo"):
            ids = [str(i) for i, x in styles if x == st]
            if ids:
                L.append(f"  linkStyle {','.join(ids)} {style[st]}")
        L.append("```")
        return L

    def notes(self, s: dict, first: bool) -> list:
        """Notes as GitHub alerts; those marked "first" go before the step's text, the rest after its parts line."""
        alert = {"warn": "WARNING", "tip": "TIP", "note": "NOTE", "variant": "NOTE", "caution": "CAUTION", "important": "IMPORTANT"}
        L = []
        for n in s.get("notes", []):
            if web_only(n) or bool(n.get("first")) != first:
                continue
            body = self.h(n["t"])
            if n.get("if"):
                body = f"*({self.cond_label(n['if'])})* {body}"
            L += [f"> [!{alert.get(n['k'], 'NOTE')}]", f"> {body}", ""]
        return L

    def step(self, s: dict, movers: list) -> list:
        L = [f"### Step {s['num']}: {s['title']}", ""]
        status = []
        if s.get("state"):
            st = self.states[s["state"]]
            status.append(f"**{st['md']} {st['label']}**" if st.get("md") else f"**{st['label']}**")
        if s.get("wires"):
            status.append("Wires: " + " ".join(f"`{w}`" for w in s["wires"]))
        if s.get("refs"):
            status.append("📖 " + " · ".join(f"[{a}]({self.link(b)})" for a, b in s["refs"]))
        if status:
            L += [" · ".join(status), ""]
        L += self.notes(s, first=True)   # e.g. "press empty, hand on the E-stop" before the action it guards
        url = self.d.get("markdown", {}).get("url")
        if url and "3d" in [x.get("stage") for x in [s, *s.get("scenes", [])]]:
            L += [f"▶ [Watch this step in the interactive manual]({url}#{step_anchor(s['num'], s['title'])})", ""]
        if s.get("stage") == "svg":
            path = self.d["svgs"][s["svg"]]
            L += [f"![{s['title']}]({self.link(path)})", ""]
        for t in s.get("text", []):
            if not web_only(t):
                L += [self.item(t), ""]
        for d in s.get("decisions", []):
            L.append(f"**{d['q']}**")
            L += [f"- **{o['label']}:** {o['result']}" for o in d["options"]]
            if d.get("ref"):
                L.append(f"- Details: [{d['ref'][0]}]({self.link(d['ref'][1])})")
            L.append("")
        if s.get("list"):
            L += [f"{i}. {self.item(t)}" for i, t in enumerate([x for x in s["list"] if not web_only(x)], 1)] + [""]
        if s.get("table"):
            L += self.table(s["table"]["head"], s["table"]["rows"]) + [""]
        if s.get("checklist"):
            L += [f"- [ ] {self.item(t)}" for t in s["checklist"] if not web_only(t)] + [""]
        if s.get("stage") == "map":
            L += self.diagram(s) + [""]
        names = {}
        for _, hits in movers:
            for p in hits:
                if not p.get("variantOf") and not p.get("loose"):   # bench tools are not parts of the build
                    names[p["name"]] = names.get(p["name"], 0) + 1
        for x in s.get("extras", []):
            if isinstance(x, dict) and x.get("if"):
                continue
            names[x["name"]] = names.get(x["name"], 0) + x["qty"]
        if names:
            L += ["Parts: " + "; ".join(f"{n} × {k}" for k, n in names.items()), ""]
        L += self.notes(s, first=False)
        g = s.get("gate")
        if g:
            L.append(f"> ✅ **{g.get('title', 'Gate')}:** {self.h(g['text'])}".rstrip())   # a gate may be its table alone
            if g.get("rows"):
                L += [">"] + self.table(g["head"], g["rows"], "> ")
            if g.get("fail"):
                L += [">", f"> If it fails: {self.h(g['fail'])}"]
            if g.get("back"):
                b = next((x for x in self.d["steps"] if x["num"] == g["back"]), None)
                title = b["title"] if b else next(t for ph in self.d["phases"] for n, t in ph["steps"] if n == g["back"])
                L += [">", f"> If it fails, go back to [Step {g['back']}](#{step_anchor(g['back'], title)})."]
            L.append("")
        for x in s.get("md", []):
            L += [x, ""]
        return L

    def render(self, mover_map: dict) -> str:
        d, mk = self.d, self.d.get("markdown", {})
        L = [f"<!-- Generated by build_site.py from {mk.get('source', 'steps.json')}. Edit that file, not this one. -->", "",
             f"# {mk.get('title', d['meta']['title'])}", ""]
        if mk.get("url"):
            L += [f"**Interactive version:** [{mk['url']}]({mk['url']}): the same steps as a 3D, animated manual.", ""]
        for x in mk.get("intro", []):
            L += [x, ""]
        L += ["## Contents", "", "| Phase | Steps |", "|---|---|"]
        for ph in d["phases"]:
            L.append(f"| [{ph['n']} · {ph['title']}](#{slug('Phase ' + str(ph['n']) + ': ' + ph['title'])}) | {ph['steps'][0][0]}–{ph['steps'][-1][0]} |")
        L += ["", "---", ""]
        for x in mk.get("preface", []):
            L += [x, ""]
        by_num = {s["num"]: s for s in d["steps"]}
        refs = {}
        for ph in d["phases"]:
            L += [f"## Phase {ph['n']}: {ph['title']}", ""]
            for x in ph.get("intro", []):
                L += [x, ""]
            if ph.get("mermaid"):
                L += ["```mermaid", ph["mermaid"].rstrip(), "```", ""]
            for num, title in ph["steps"]:
                s = by_num.get(num)
                if not s:
                    L += [f"### Step {num}: {title}", "", "*Not written yet.*", ""]
                    continue
                L += self.step(s, mover_map.get(num, []))
                for a, b in s.get("refs", []):
                    refs.setdefault((a.split(":")[0], b.split("#")[0]), []).append(num)
            for x in ph.get("outro", []):
                L += [x, ""]
            L += ["---", ""]
        if refs:
            L += ["## Reference docs used by this manual", "", "| Doc | Steps |", "|---|---|"]
            seen = {}
            for (label, path), nums in refs.items():
                seen.setdefault(path, (label, []))[1].extend(nums)
            for path, (label, nums) in seen.items():
                L.append(f"| [{os.path.basename(path)}]({self.link(path)}) | {', '.join(dict.fromkeys(nums))} |")
            L.append("")
        return "\n".join(L).rstrip() + "\n"


# ---------------------------------------------------------------- fidelity to the original doc
def _plain(s: str) -> str:
    s = re.sub(r"<a [^>]*>(.*?)</a>", r"\1", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"<[^>]+>|\*\*|`|^> ?\[![A-Z]+\]|^>\s?|^\d+\.\s|^- (\[ \] )?", "", s, flags=re.M)
    s = re.sub(r"\*([^*\n]+?)\*", r"\1", s)   # markdown italics (<i> on the new side is already gone)
    s = s.replace("–", "-").replace("—", "-").replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def compare(data: dict, original_md: str) -> list:
    """Report step items whose text is not in the original step, original text the step no longer covers,
    and lost bold or links.

    The original is the hand-written doc the manual replaces. Items marked {"on": "web"} are page-only
    additions and are skipped. Gate titles, gate "go back" links, decision refs and embedded images are
    rendered from their own fields, so they are not counted as formatting."""
    with open(original_md, encoding="utf-8") as f:
        md = f.read()
    secs = {m.group(1): m.group(2) for m in re.finditer(r"^#{2,4} Step ([\d.]+):.*?\n(.*?)(?=^#{2,4} |\Z)", md, re.M | re.S)}
    # A doc section runs to the next heading, so a phase's closing text lands in its last step: lines the twin
    # carries in that phase's "outro", or in the step's own "md" lines, are not the step's text. Intros follow the
    # phase heading and never fall inside a step.
    outro_of = {ph["steps"][-1][0]: {l for x in ph.get("outro", []) for l in x.splitlines()} for ph in data["phases"]}
    out = []
    for s in data["steps"]:
        raw = secs.get(s["num"])
        if raw is None:
            out.append(f"step {s['num']}: no such step in {os.path.basename(original_md)}")
            continue
        carried = outro_of.get(s["num"], set()) | {l for x in s.get("md", []) for l in x.splitlines()}
        raw = "\n".join(l for l in raw.splitlines() if not (l.strip() and l in carried))
        sec = _plain(raw)
        sents = re.split(r"(?<=[.:;!?|])\s+", sec)
        # Everything the new step says, in one text, to check the original is still covered.
        said = [x if isinstance(x, str) else x.get("t", "") for k in ("text", "list", "checklist", "notes") for x in s.get(k, [])]
        g = s.get("gate", {})
        said += [g.get("title", "Gate"), g.get("text", ""), g.get("fail", ""), f"go back to step {g['back']}" if g.get("back") else ""]
        said += [c for r in g.get("rows", []) + s.get("table", {}).get("rows", []) for c in (r if isinstance(r, list) else r["cells"])]
        said += g.get("head", []) + s.get("table", {}).get("head", [])
        said += [f"{d['q']} {o['label']} {o['result']}" for d in s.get("decisions", []) for o in d["options"]]
        said += [label for label, _ in s.get("refs", []) + [d["ref"] for d in s.get("decisions", []) if d.get("ref")]] + s.get("wires", [])
        new_all = _plain(" ".join(said))
        items = [x for k in ("text", "list", "checklist", "notes") for x in s.get(k, [])]
        items += [s["gate"][k] for k in ("text", "fail") if s.get("gate", {}).get(k)]
        items += [c for r in s.get("table", {}).get("rows", []) for c in (r if isinstance(r, list) else r["cells"])]
        for x in items:
            if web_only(x):
                continue
            t = _plain(x if isinstance(x, str) else x["t"])
            if t and t not in sec:
                best = max(sents, key=lambda z: difflib.SequenceMatcher(None, t, z).ratio())
                out.append(f"step {s['num']}: text differs from the original\n      new: {t[:140]}\n      old: {best[:140]}")
        prose = [l for l in raw.splitlines() if l.strip() and "📖" not in l and not l.lstrip("> ").startswith(("![", "```", "|", "▶", "---"))]
        in_code = False
        for line in raw.splitlines():
            if line.startswith("```"):
                in_code = not in_code
            if in_code and line in prose:
                prose.remove(line)
        def covered(z: str) -> bool:
            def one(t: str) -> bool:
                return t in new_all or difflib.SequenceMatcher(None, t, new_all).find_longest_match(0, len(t), 0, len(new_all)).size >= 0.8 * len(t)
            parts = z.split(", and ")
            return one(z) or (len(parts) > 1 and all(len(x) >= 15 and one(x) for x in parts))

        rows = re.findall(r"^>? ?\|(.+)\|\s*$", raw, re.M)
        cells = [c for i, r in enumerate(rows) if i == 0 or not re.match(r"^[-: |]+$", rows[i - 1])  # skip header rows
                 for c in r.split("|")] if rows else []
        cells = [c for r in rows[2:] for c in r.split("|")] if len(rows) > 2 and re.match(r"^[-: |]+$", rows[1]) else cells
        for cell in cells:
            for z in re.split(r"(?<=[.:;!?])\s+", _plain(cell)):
                if len(z) > 2 and not set(z) <= set("-: ") and not covered(z):
                    out.append(f"step {s['num']}: original table cell not covered: {z[:120]}")
        for z in re.split(r"(?<=[.:;!?])\s+", _plain("\n".join(prose))):
            z = re.sub(r"^(✅ )?gate( ?, ?phase \d+)?: ?|^[⚡🔌💻] ?\w+( only)?( · )?", "", z).strip(" ·|")
            if len(z) > 12 and not covered(z):
                out.append(f"step {s['num']}: original text not covered: {z[:160]}")
        body = "\n".join(l for l in raw.splitlines() if "📖" not in l and not l.startswith(("![", "**⚡", "**🔌", "**💻", "▶")))
        body = re.sub(r"✅ \*\*[^*]*\*\*", "", body)
        body = re.sub(r"go back to \[Step [\d.]+\]\(#[^)]*\)", "", body)
        blob = json.dumps({k: v for k, v in s.items() if k in ("text", "list", "checklist", "notes", "gate", "table")}, ensure_ascii=False)
        ob, ol = body.count("**") // 2, len(re.findall(r"\]\((?!https?:)", body)) - len([d for d in s.get("decisions", []) if d.get("ref")])
        nb, nl = blob.count("<b>"), blob.count("<a ")
        if nb < ob or nl < max(0, ol):
            out.append(f"step {s['num']}: formatting lost (bold {ob} -> {nb}, links {max(0, ol)} -> {nl})")
    return out


# ---------------------------------------------------------------- checks
STAGES = {"3d", "map", "svg", "flow", "card", "card-plain"}


def check_views(s: dict, movers: list, parts: list, data: dict) -> list:
    """Errors in what a step's views show: stages, focus, and movers and callouts that name a part no view shows."""
    errs, where, scenes = [], f"step {s['num']}", s.get("scenes", [])
    by_base = {p.get("variantOf") or p["id"]: p for p in parts}
    views = []   # (drawn in 3D, bench ids or None) of each view
    for i, v in enumerate(scenes or [{}]):
        at = f"{where}, view {i + 1}" if scenes else where
        kind = v.get("stage") or s.get("stage")
        if kind not in STAGES:
            errs.append(f"{at}: unknown stage '{kind}'")
        if kind == "svg" and s.get("svg") not in data.get("svgs", {}):
            errs.append(f"{at}: unknown svg '{s.get('svg')}'")
        if kind == "map" and s.get("map", {}).get("diagram") not in data.get("diagrams", {}):
            errs.append(f"{at}: unknown diagram '{s.get('map', {}).get('diagram')}'")
        if scenes and not v.get("label"):
            errs.append(f"{at}: no label")
        errs += [f"{at}: focus names unknown part '{b}'" for b in v.get("focus", []) if b not in by_base]
        bench = s.get("bench", []) + v.get("bench", []) if "bench" in s or "bench" in v else None
        views.append((kind == "3d", None if s.get("only") or s.get("whole") else bench))
    errs += [f"{where}: focus names unknown part '{b}'" for b in s.get("focus", []) if b not in by_base]

    def shown(base: str, view: tuple) -> bool:
        drawn, bench = view
        if by_base[base]["kind"] == "insert":   # comes along with its host
            return drawn
        return drawn and (base in bench if bench is not None else not by_base[base].get("loose"))

    items = [("callout", c, [c["part"]]) for c in s.get("callouts", [])]
    items += [("mover", m, sorted({p.get("variantOf") or p["id"] for p in hits})) for m, (_, hits) in zip(s.get("movers", []), movers)]
    for what, x, bases in items:
        n = x.get("scene")
        if n is not None and not 0 <= n < len(scenes):
            errs.append(f"{where}: {what} for scene {n}, but the step has {len(scenes)} views (counted from 0)")
            continue
        for base in bases:
            if base not in by_base:
                errs.append(f"{where}: {what} names unknown part '{base}'")
            elif not any(shown(base, v) for v in (views if n is None else [views[n]])):
                errs.append(f"{where}: {what} on '{base}', which {'no view shows' if n is None else f'view {n + 1} does not show'}")
    return errs


def check(data: dict, repo: str, movers: list, parts: list) -> tuple:
    """Returns (errors, warnings)."""
    errs, warns = [], []
    anchors_cache = {}
    nums = {n for ph in data["phases"] for n, _ in ph["steps"]}
    anchors_all = {step_anchor(n, t) for ph in data["phases"] for n, t in ph["steps"]} | \
                  {slug(f"Phase {ph['n']}: {ph['title']}") for ph in data["phases"]}
    for s in data["steps"]:
        where = f"step {s['num']}"
        if s["num"] not in nums:
            errs.append(f"{where}: not in any phase outline")
        for label, path in s.get("refs", []) + [d["ref"] for d in s.get("decisions", []) if d.get("ref")]:
            if re.match(r"https?:", path):
                continue
            p, _, frag = path.partition("#")
            full = os.path.join(repo, p)
            if not os.path.exists(full):
                errs.append(f"{where}: ref '{label}' -> missing file {p}")
            elif frag and p.endswith(".md"):
                anchors_cache.setdefault(full, heading_anchors(full))
                if frag not in anchors_cache[full]:
                    errs.append(f"{where}: ref '{label}' -> no heading #{frag} in {p}")
        for href in re.findall(r'href=\\?"([^"\\]+)', json.dumps(s, ensure_ascii=False)):
            p, _, frag = href.partition("#")
            full = os.path.join(repo, p)
            if re.match(r"https?:|mailto:", href):
                continue
            if not p:
                if frag not in anchors_all:
                    errs.append(f"{where}: inline link #{frag} is not a step or phase anchor")
            elif not os.path.exists(full):
                errs.append(f"{where}: inline link -> missing file {p}")
            elif frag and p.endswith(".md"):
                anchors_cache.setdefault(full, heading_anchors(full))
                if frag not in anchors_cache[full]:
                    errs.append(f"{where}: inline link -> no heading #{frag} in {p}")
        if s.get("gate", {}).get("back") and s["gate"]["back"] not in nums:
            errs.append(f"{where}: gate goes back to unknown step {s['gate']['back']}")
    for s, ms in zip(data["steps"], movers):
        errs += check_views(s, ms, parts, data)
        for pat, hits in ms:
            if not hits:
                errs.append(f"step {s['num']}: mover pattern '{pat}' matches no part")
    for key, path in data.get("svgs", {}).items():
        if not os.path.exists(os.path.join(repo, path)):
            errs.append(f"svg '{key}': missing file {path}")
    # A part with no mover and no parent only ever shows in the overview and in "whole" steps.
    fitted = {p["id"] for ms in movers for _, hits in ms for p in hits}
    on_bench = {b for s in data["steps"] for x in [s, *s.get("scenes", [])] for b in x.get("bench", [])}
    bases = {p.get("variantOf") or p["id"] for p in parts}
    errs += [f"bench names unknown part '{b}'" for b in sorted(on_bench - bases)]
    unplaced = warns if len(data["steps"]) < len(nums) else errs   # it may belong to a step still unwritten
    for p in parts:
        base = p.get("variantOf") or p["id"]
        if p.get("loose"):
            if base not in on_bench:
                unplaced.append(f"loose part '{p['id']}' is on no step's bench, so it is never shown")
            continue
        if p["kind"] == "context" or p.get("parent") or base in fitted or p["id"] in fitted:
            continue
        unplaced.append(f"part '{p['id']}' is never fitted by a step and has no parent (add a mover, or kind 'context')")
    return errs, warns


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("steps"); ap.add_argument("model_dir"); ap.add_argument("out_dir")
    ap.add_argument("--repo", required=True); ap.add_argument("--template", default=DEFAULT_TEMPLATE)
    ap.add_argument("--md", action="store_true"); ap.add_argument("--check", action="store_true")
    ap.add_argument("--md-out", help="write the markdown here instead of steps.json markdown.out (for previews)")
    ap.add_argument("--compare", metavar="ORIGINAL_MD", help="report step text that differs from the hand-written doc the manual replaces")
    a = ap.parse_args()

    with open(a.steps, encoding="utf-8") as f:
        data = json.load(f)
    titles = {n: t for ph in data["phases"] for n, t in ph["steps"]}
    for s in data["steps"]:
        s.setdefault("title", titles.get(s["num"], s["num"]))   # titles live in the phase outline
    with open(os.path.join(a.model_dir, "model-meta.json")) as f:
        meta = json.load(f)
    parts = meta["parts"]
    movers = expand_movers(data["steps"], parts)

    svg_paths = data.get("svgs", {})
    page_data = {**data, "svgPaths": svg_paths, "svgs": {}}
    for k, p in svg_paths.items():
        fp = os.path.join(a.repo, p)
        if os.path.exists(fp):
            with open(fp, encoding="utf-8") as f:
                page_data["svgs"][k] = f.read()
    page_data.pop("markdown", None)
    with open(a.template, encoding="utf-8") as f:
        tpl = f.read()
    m = data["meta"]
    html = (tpl.replace("__MANUAL_DATA__", json.dumps(page_data, ensure_ascii=False).replace("</", "<\\/"))
               .replace("__TITLE__", m["title"]).replace("__ARIA__", m.get("aria", f"Line drawing of {m['title']}. Drag to turn, scroll to zoom, click a part to identify it.")))
    with open(os.path.join(a.model_dir, "model.bin"), "rb") as f:
        b64 = base64.b64encode(gzip.compress(f.read(), 9, mtime=0)).decode()
    model_js = (f"// Interactive manual model ({meta.get('source', '')}). Generated by build_model.py; do not edit.\n"
                f"window.MANUAL_MODEL = {{meta: {json.dumps(meta)},\nbin: \"{b64}\"}};\n")

    md_text, md_path = None, data.get("markdown", {}).get("out")
    if md_path:
        mover_map = {s["num"]: ms for s, ms in zip(data["steps"], movers)}
        md_text = Md(data, a.repo, md_path, parts).render(mover_map)

    if a.compare:
        diffs = compare(data, a.compare)
        for d in diffs:
            print("DIFF", d)
        print(f"{len(diffs)} differences from {a.compare}")
        sys.exit(1 if diffs else 0)

    if a.check:
        errs, warns = check(data, a.repo, movers, parts)
        outs = {os.path.join(a.out_dir, "index.html"): html, os.path.join(a.out_dir, "model.js"): model_js}
        if md_path:
            outs[a.md_out or os.path.join(a.repo, md_path)] = md_text or ""
        for path, want in outs.items():
            have = open(path, encoding="utf-8").read() if os.path.exists(path) else None
            if have != want:
                errs.append(f"stale: {os.path.relpath(path, a.repo)} differs from what the source generates (re-run the build)")
        for w in warns:
            print("WARN", w)
        for e in errs:
            print("ERROR", e)
        print(f"{len(data['steps'])} steps, {len(parts)} parts, {len(errs)} problems, {len(warns)} warnings")
        sys.exit(1 if errs else 0)

    os.makedirs(a.out_dir, exist_ok=True)
    with open(os.path.join(a.out_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)
    with open(os.path.join(a.out_dir, "model.js"), "w", encoding="utf-8") as f:
        f.write(model_js)
    if a.md and md_text is not None:
        md_file = a.md_out or os.path.join(a.repo, md_path)
        os.makedirs(os.path.dirname(os.path.abspath(md_file)), exist_ok=True)
        with open(md_file, "w", encoding="utf-8") as f:
            f.write(md_text)
    errs, warns = check(data, a.repo, movers, parts)
    for e in errs + warns:
        print("WARN", e)
    md_note = f", {a.md_out or md_path}" if a.md and md_path else ""
    print(f"wrote {a.out_dir}/index.html ({len(html)} B), model.js ({len(model_js)} B){md_note}")


if __name__ == "__main__":
    main()
