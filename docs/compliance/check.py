#!/usr/bin/env python3
"""Validate the local compliance register; never certify legal compliance."""
import argparse
import json
import sys
from datetime import date
from pathlib import Path

IDS = {f"NCL-{i:02d}" for i in range(1, 11)}
STATUSES = {"PENDENTE", "EVIDENCIA_PARCIAL", "VALIDADO", "NAO_APLICAVEL_JUSTIFICADO"}
MANDATORY = {"NCL-01", "NCL-02", "NCL-10"}


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def iso_date(value):
    if not nonempty(value):
        return False
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def validate(reg):
    errors, pending = [], []
    if not isinstance(reg, dict):
        return ["register must be an object"], []
    if type(reg.get("schema_version")) is not int or reg["schema_version"] != 1:
        errors.append("unsupported schema_version")
    if not iso_date(reg.get("baseline_date")):
        errors.append("invalid baseline_date")
    if not nonempty(reg.get("repository")):
        errors.append("missing repository")
    if reg.get("classification") not in ("PRODUTO_NEXUS", "SERVICO_INTERNO", "INATIVO", "PENDENTE"):
        errors.append("invalid classification")
    if reg.get("classification") == "PENDENTE":
        pending.append("classification")
    if not nonempty(reg.get("owner")):
        pending.append("owner")
    approval = reg.get("release_approval")
    if not (isinstance(approval, dict) and nonempty(approval.get("reviewer"))
            and iso_date(approval.get("date")) and nonempty(approval.get("ref"))):
        pending.append("release_approval")
    controls = reg.get("controls")
    if not isinstance(controls, list):
        return errors + ["controls must be a list"], pending
    seen = set()
    for c in controls:
        if not isinstance(c, dict):
            errors.append("control must be an object")
            continue
        cid, status = c.get("id"), c.get("status")
        if not isinstance(cid, str) or cid not in IDS or cid in seen:
            errors.append("unknown or duplicate control ID")
            continue
        seen.add(cid)
        if not nonempty(c.get("title")) or not nonempty(c.get("criteria")):
            errors.append(f"{cid}: missing title or criteria")
        if not isinstance(status, str) or status not in STATUSES:
            errors.append(f"{cid}: invalid status")
            continue
        evidence = c.get("evidence")
        if not isinstance(evidence, list) or any(not isinstance(e, dict) for e in evidence):
            errors.append(f"{cid}: invalid evidence list")
            continue
        if status in ("PENDENTE", "EVIDENCIA_PARCIAL"):
            pending.append(cid)
            continue
        if not nonempty(c.get("reviewer")) or not iso_date(c.get("review_date")):
            errors.append(f"{cid}: missing reviewer or review date")
        if not evidence or not all(nonempty(e.get("kind")) and nonempty(e.get("ref"))
                                   and nonempty(e.get("environment")) and iso_date(e.get("date"))
                                   and nonempty(e.get("reviewer")) for e in evidence):
            errors.append(f"{cid}: incomplete reviewed evidence")
        if status == "VALIDADO" and not any(e.get("kind") != "DOCUMENTAL_PRELIMINAR" for e in evidence):
            errors.append(f"{cid}: preliminary documentation alone is insufficient")
        if status == "NAO_APLICAVEL_JUSTIFICADO":
            if cid in MANDATORY:
                errors.append(f"{cid}: mandatory governance control cannot be N/A")
            if not nonempty(c.get("not_applicable_reason")):
                errors.append(f"{cid}: missing N/A justification")
    if seen != IDS:
        errors.append("missing controls: " + ", ".join(sorted(IDS - seen)))
    return errors, pending


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--register", type=Path, default=Path(__file__).resolve().with_name("CONTROL_REGISTER.json"))
    parser.add_argument("--release", action="store_true", help="fail if recorded approvals or controls remain pending")
    args = parser.parse_args()
    try:
        reg = json.loads(args.register.read_text(encoding="utf-8"))
        errors, pending = validate(reg)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        return 1
    print("Register structure: OK")
    if pending:
        print("Pending: " + ", ".join(pending))
        return 2 if args.release else 0
    print("Recorded controls complete; independent evidence and legal review remain necessary.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
