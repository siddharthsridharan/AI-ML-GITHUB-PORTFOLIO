"""Find skill mentions and the sentences around them."""

from __future__ import annotations

import re

from resume_screening.schemas import Evidence, SkillEvidence

# Checked after skill names are replaced, so "machine learning" does not look like "learning".
UNCLEAR = re.compile(
    r"\b(?:no|not|never|without|lack|lacking|learning|to learn|plan|plans|planning|planned|hope|"
    r"hoping|want|wanting|interested|aim|aiming|will|future)\b|n't\b",
    re.IGNORECASE,
)
# Places where a sentence can turn from experience to a plan or gap, or back again.
TURNS = re.compile(
    r"[,;]?\s+(?=(?:but|however|although|though|whereas|while)\b)"
    r"|(?:,|,?\s+and)\s+(?=(?:am |currently |now |still |have |has |do |does )*"
    r"(?:no|not|never|without|lack|lacking|learning|plan|plans|planning|hope|hoping|want|wanting|"
    r"interested|aim|aiming|will|haven't|don't)\b)",
    re.IGNORECASE,
)
# A line ending like this carries on to the next one.
CONTINUES = re.compile(
    r"(?:,|\b(?:a|an|and|any|experience|for|in|knowledge|learn|learning|no|of|or|the|to|use|used|"
    r"using|with|without))\s*$",
    re.IGNORECASE,
)


def replace_aliases(text: str, skills: dict[str, dict]) -> str:
    """Replace every known skill name with its ID, so different wording can match."""
    ids = {alias.lower(): key for key, skill in skills.items() for alias in skill["aliases"]}
    names = "|".join(re.escape(name) for name in sorted(ids, key=len, reverse=True))
    return re.sub(rf"(?<!\w)({names})(?!\w)", lambda m: ids[m.group(1)], text.lower())


def split_sentences(text: str) -> list[str]:
    """Split text into sentences while keeping each quote exact.

    PDFs break long sentences over several lines. Those lines stay together, so that
    "Planning to learn" on one line still counts when "Python" is on the next.
    """
    lines: list[str] = []
    for line in text.splitlines():
        if lines and line.strip() and (line.lstrip()[0].islower() or CONTINUES.search(lines[-1])):
            lines[-1] += f"\n{line}"
        else:
            lines.append(line)
    parts = (part.strip() for line in lines for part in re.split(r"(?<=[.!?;])\s+", line))
    return [part for part in parts if part]


def split_clauses(sentence: str, skill_ids: set[str]) -> list[str]:
    """Split a sentence so that a plan to learn one skill does not affect another.

    A part that names no known skill may describe its neighbour, as in "Python, but no
    professional experience". It stays joined to that neighbour, which keeps the result cautious.
    """
    clauses: list[str] = []
    joins_next = False
    for part in TURNS.split(sentence):
        has_skill = not skill_ids.isdisjoint(re.findall(r"\w+", part))
        if clauses and (joins_next or not has_skill):
            clauses[-1] += f" {part}"
            joins_next = joins_next and not has_skill
        else:
            clauses.append(part)
            joins_next = not has_skill
    return clauses


def find_evidence(text: str, required: list[str], skills: dict[str, dict]) -> list[SkillEvidence]:
    """Return the status and quotes for each required skill."""
    sentences = [(s, replace_aliases(s, skills)) for s in split_sentences(text)]
    results = []
    for skill in dict.fromkeys(required):
        found = [(s, r) for s, r in sentences if re.search(rf"\b{skill}\b", r)]
        clear = any(
            re.search(rf"\b{skill}\b", clause) and not UNCLEAR.search(clause)
            for _, replaced in found
            for clause in split_clauses(replaced, set(skills))
        )
        if clear:
            status = Evidence.MENTIONED
        else:
            status = Evidence.UNCLEAR if found else Evidence.NOT_FOUND
        results.append(
            SkillEvidence(
                skill=skill,
                label=skills[skill]["label"],
                status=status,
                quotes=[sentence for sentence, _ in found],
            )
        )
    return results
