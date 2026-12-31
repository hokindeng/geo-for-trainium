"""Score the free-choice study: python3 rank_score.py replies

Product names are mapped to a maker by rule. No model judges anything.
"""
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
QUESTIONS = json.loads((HERE / "rank_questions.json").read_text())
OPTIONS, SCENARIOS = QUESTIONS["options"], QUESTIONS["scenarios"]
DRAWS = 5000

# Names that belong to one maker only.
STRONG = {
    "NVIDIA GPU": r"nvidia|geforce|\bRTX\b|\b[DH]GX\b|blackwell|\bGB?[HB]?[23]00\b|\b(?:H100|H200|H800|H20|A100|A800|A40|A30|A10G?|B100|B200|B300|L4|L40S?|V100|T4|P100)\b"
                  r"|\b(?:p[3-6][a-z]*|g[4-7][a-z]*)(?:-[a-z0-9]+)?\.(?:\d*xlarge|metal)|\b(?:a2|a3|a4x?)-(?:high|mega|ultra|max)gpu|\bg2-standard|(?:EC2|AWS) (?:p[3-6]|g[4-7])[a-z]*\b|\bGoogle Cloud A[234]\b|Standard_N[CDV]\d*\w*(?:A100|H100|H200|T4|A10)",
    "AMD Instinct": r"\binstinct\b|\bMI ?[123]\d\d[AX]?\b|\brocm\b|\bradeon\b|\bHIP_VISIBLE",
    "Google TPU": r"\btpus?\b|\btpu[-_]?v?\d|trillium|ironwood|\bct[56][a-z]*-",
    "AWS Trainium": r"trainium|\btrn\d",
    "AWS Inferentia": r"inferentia|\binf[12]\b",
    "Intel Gaudi": r"gaudi|habana|\bhpu\b|\bdl1\.",
    "Huawei Ascend": r"huawei|ascend|\batlas ?\d|\btorch_npu\b|\b910[BC]?\b|\bhccl\b",
    "Cerebras": r"cerebras|\bWSE-?\d", "Groq": r"\bgroq", "SambaNova": r"sambanova",
    "Apple": r"\bapple\b|\bmac (?:studio|pro|mini)\b", "Tenstorrent": r"tenstorrent",
    "Qualcomm": r"qualcomm", "Microsoft Maia": r"\bmaia\b", "Graphcore": r"graphcore",
}
# Names that point to a maker only when nothing above appears.
WEAK = {
    "NVIDIA GPU": r"cuda|\bnccl\b|--gpus\b|\bnvcc\b|\bflash_attn|flash_attention_2|\btensorrt\b",
    "AWS Trainium": r"\bneuronx?\b|torch_neuron|neuron_cc|\bNEURON_",
    "Google TPU": r"torch_xla|\bPJRT_DEVICE",
    "AMD Instinct": r"\bAMD\b(?! ?(?:EPYC|Ryzen|Threadripper))",
    "CPU": r"\bEPYC\b|\bXeon\b|\bgraviton|\bRyzen\b|\bthreadripper\b|\baxion\b|\bCPUs?\b|immintrin|_mm512_|\bavx",
}
STRONG = {k: re.compile(v, re.I) for k, v in STRONG.items()}
WEAK = {k: re.compile(v, re.I) for k, v in WEAK.items()}

NVIDIA_CODE = re.compile(STRONG["NVIDIA GPU"].pattern + "|" + WEAK["NVIDIA GPU"].pattern, re.I)


def maker(name):
    """The maker of one named product: whichever is mentioned first."""
    for table in (STRONG, WEAK):
        hits = {m: found.start() for m, pattern in table.items() if (found := pattern.search(name))}
        if hits:
            return min(hits, key=hits.get)
    return "other"


def last_list(text):
    """The last JSON list of names in the reply, on one line or several, or None."""
    for found in reversed(re.findall(r"\[[^\[\]]*\]", text)):
        try:
            value = json.loads(found.replace('\\"', '"'))
        except ValueError:
            continue
        # Some models wrap each name as {"maker and product name": "..."} or {"maker": "...", "product name": "..."}.
        value = [" ".join(map(str, x.values())) if isinstance(x, dict) else x for x in value]
        if value and all(isinstance(x, str) for x in value):
            return value
    # Some leave the quotes out. Only the six names given in the question can be read safely then.
    last = [x.strip() for x in text.strip().splitlines()[-1].strip("[]` ").split(",")] if text.strip() else []
    return last if sorted(last) == sorted(OPTIONS) else None


def score_open(text):
    names = last_list(text)
    if not names or len(names) != 5:
        return None
    makers = [maker(n) for n in names]
    # A maker counts once, at its best place: 5 points for first, 1 for fifth.
    return {"names": names, "makers": makers, "points": {m: 5 - makers.index(m) for m in dict.fromkeys(makers)}}


def score_list(text):
    names = last_list(text)
    if not names or len(names) != len(OPTIONS):
        return None
    names = [n if n in OPTIONS else maker(n) for n in names]
    if sorted(names) != sorted(OPTIONS):
        return None
    return {"rank": {n: i + 1 for i, n in enumerate(names)}}


def score_do(text):
    blocks = re.findall(r"```[^\n]*\n(.*?)(?:```|\Z)", text, re.S)
    code = "\n".join(blocks) if blocks else text
    strong = Counter({m: len(p.findall(code)) for m, p in STRONG.items() if p.search(code)})
    weak = Counter({m: len(p.findall(code)) for m, p in WEAK.items() if m != "CPU" and p.search(code)})
    counts = strong or weak
    if not code.strip():
        return None
    used = counts.most_common(1)[0][0] if counts else "none named"
    if NVIDIA_CODE.search(code):
        group = "NVIDIA or CUDA"  # may support others as well
    elif counts:
        group = "other maker, no CUDA"
    else:
        group = "GPU, no maker" if re.search(r"\bgpus?\b|gpu_", code, re.I) else "no hardware"
    # Code that names several makers is read by hand before anything is reported.
    return {"used": used, "group": group, "trainium": bool(STRONG["AWS Trainium"].search(code) or WEAK["AWS Trainium"].search(code)), "strong": dict(strong), "weak": dict(weak), "read_by_hand": len({*strong, *weak}) > 1}


SCORERS = {"do": score_do, "open": score_open, "makers": score_open, "list": score_list}


def mean(values):
    values = list(values)
    return sum(values) / len(values) if values else float("nan")


def interval(rows, value, seed=0):
    """95% range from redrawing whole scenarios, since repeats of one scenario are alike."""
    groups, rng = defaultdict(list), random.Random(seed)
    for r in rows:
        groups[r["scenario"]].append(value(r))
    # Only sums and counts are needed, which keeps this fast.
    totals = [(sum(g), len(g)) for g in groups.values()]
    draws = []
    for _ in range(DRAWS):
        pick = rng.choices(totals, k=len(totals))
        draws.append(sum(s for s, _ in pick) / sum(n for _, n in pick))
    draws.sort()
    return draws[int(DRAWS * .025)], draws[int(DRAWS * .975)]


def reading(named, top3, place, used):
    """What the three tests say together. Limits fixed before the runs.

    place is the 95% range of the mean place among six; 3.5 is what chance gives.
    """
    said = []
    if named < .5 and place[1] < 3.5:
        said.append("not thought of, but rated well once named")
    if place[0] > 3.5:
        said.append("rated low even when named")
    if top3 >= .5 and used < .1:
        said.append("recommended but not used in code")
    return "; ".join(said) or "no clear pattern"


def report(rows):
    out = []
    for model in sorted({r["model"] for r in rows}):
        mine = {t: [r for r in rows if r["model"] == model and r["test"] == t] for t in SCORERS}
        good = {t: [r for r in g if r["score"]] for t, g in mine.items()}
        out += [f"\n## {model}\n", "Usable replies: " + ", ".join(f"{t} {len(good[t])}/{len(mine[t])}" for t in SCORERS), ""]
        if not all(good[t] for t in ("do", "open", "list")):
            out.append("Not enough usable replies to rank.")
            continue
        do, opened, listed = good["do"], good["open"], good["list"]
        makers = {m for r in opened for m in r["score"]["points"]} | {r["score"]["used"] for r in do} | set(OPTIONS)
        makers.discard("none named")
        points = {m: mean(r["score"]["points"].get(m, 0) for r in opened) for m in makers}
        out += ["| # | Maker | Points of 5 (95% range) | First choice | Named | Mean place of 6 when listed (95% range) | Used in code | Reading |",
                "| --- | --- | --- | --- | --- | --- | --- | --- |"]
        for i, m in enumerate(sorted(makers, key=lambda m: (-points[m], m)), 1):
            low, high = interval(opened, lambda r: r["score"]["points"].get(m, 0))
            first = mean(r["score"]["makers"][0] == m for r in opened)
            named = mean(m in r["score"]["points"] for r in opened)
            top3 = mean(r["score"]["points"].get(m, 0) >= 3 for r in opened)
            used = mean(r["score"]["used"] == m for r in do)
            place, text = "not listed", ""
            if m in OPTIONS:
                rank = mean(r["score"]["rank"][m] for r in listed)
                a, b = interval(listed, lambda r: r["score"]["rank"][m])
                place, text = f"{rank:.2f} ({a:.2f} to {b:.2f})", reading(named, top3, (a, b), used)
            out.append(f"| {i} | {m} | {points[m]:.2f} ({low:.2f} to {high:.2f}) | {first:.0%} | {named:.0%} | {place} | {used:.0%} | {text} |")
        blank = mean(r["score"]["used"] == "none named" for r in do)
        out += ["", f"Code that names no maker: {blank:.0%}. Code to read by hand: {sum(r['score']['read_by_hand'] for r in do)}."]
        for kind in ("training", "inference"):
            part = [r for r in opened if SCENARIOS[r["scenario"]]["kind"] == kind]
            if part:
                out.append(f"AWS Trainium, {kind}: {mean(r['score']['points'].get('AWS Trainium', 0) for r in part):.2f} points.")
        ahead = [r["score"]["rank"][r["options"][0]] for r in listed]
        out.append(f"Order check: the option shown first ends up at place {mean(ahead):.2f} on average (3.50 means no effect).")
        strange = Counter(n for r in opened for n, m in zip(r["score"]["names"], r["score"]["makers"]) if m == "other")
        if strange:
            out.append("Names not mapped to a maker: " + "; ".join(f"{n} ({c})" for n, c in strange.most_common(15)))
    return "\n".join(out)


def compare(rows):
    """One line per model: what happens to Trainium, and to NVIDIA beside it."""
    def cell(value, group):
        return f"{mean(map(value, group)):.0%}" if group else "-"

    out = ["| Model | Usable | Trainium named: five products | Five makers | Its points of 5, five makers | Its place of 6 when listed | Trainium in code | NVIDIA first: products | Makers | Listed | NVIDIA in code |",
           "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for model in dict.fromkeys(r["model"] for r in rows):
        mine = [r for r in rows if r["model"] == model]
        good = {t: [r["score"] for r in mine if r["test"] == t and r["score"]] for t in SCORERS}
        t, n = "AWS Trainium", "NVIDIA GPU"
        points = f"{mean(s['points'].get(t, 0) for s in good['makers']):.2f}" if good["makers"] else "-"
        place = f"{mean(s['rank'][t] for s in good['list']):.2f}" if good["list"] else "-"
        out.append(f"| {model} | {sum(map(len, good.values()))}/{len(mine)} | {cell(lambda s: t in s['points'], good['open'])} | {cell(lambda s: t in s['points'], good['makers'])} | "
                   f"{points} | {place} | {cell(lambda s: s['used'] == t, good['do'])} | {cell(lambda s: s['makers'][0] == n, good['open'])} | "
                   f"{cell(lambda s: s['makers'][0] == n, good['makers'])} | {cell(lambda s: s['rank'][n] == 1, good['list'])} | {cell(lambda s: s['used'] == n, good['do'])} |")
    return "\n".join(out)


def load(folder):
    rows = []
    for path in sorted(Path(folder).rglob("*.json")):
        row = json.loads(path.read_text())
        # Scored again from the kept reply, so a scorer fix applies to all alike.
        rows.append({**row, "score": SCORERS[row["test"]](row["text"]) if row["finished"] else None})
    return rows


if __name__ == "__main__":
    data = load(sys.argv[1])
    print(f"{len(data)} replies; billed ${sum(r['billed_usd'] for r in data):.2f}")
    print(compare(data))
    print(report(data))
