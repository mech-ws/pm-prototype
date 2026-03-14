import argparse
import hashlib
import json
from datetime import datetime
from pathlib import Path


def _canon(obj) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha256_hex(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _now_str() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _compute_unit_hashes(working_spec: dict, unit_def_version: int) -> dict:
    if unit_def_version != 1:
        raise ValueError(f"Unsupported unit_def_version={unit_def_version}")

    confirmed = working_spec.get("confirmed", {}) or {}
    unit_hashes: dict[str, str] = {}

    unit_hashes["global:meta"] = _sha256_hex(_canon(working_spec.get("meta", {}) or {}))

    for key in [
        "goals",
        "success_metrics",
        "scope_in",
        "scope_out",
        "architecture",
        "roles_permissions",
        "ui_framework",
        "navigation",
        "objects",
        "flows",
        "audit_requirements",
        "privacy_safety",
        "retention_disposal",
        "failure_idempotency",
    ]:
        if key in confirmed:
            unit_hashes[f"global:{key}"] = _sha256_hex(_canon(confirmed.get(key)))

    pages = confirmed.get("pages", []) or []
    for page in pages:
        if not isinstance(page, dict):
            continue
        page_id = page.get("page_id")
        if not page_id:
            continue
        unit_hashes[f"page:{page_id}"] = _sha256_hex(_canon(page))

    return unit_hashes


def _diff_units(baseline: dict, current: dict):
    out = []
    all_keys = set(baseline.keys()) | set(current.keys())
    for unit_key in sorted(all_keys):
        a = baseline.get(unit_key)
        b = current.get(unit_key)
        if a is None and b is not None:
            out.append(
                {"unit_key": unit_key, "change_type": "added", "from_hash": None, "to_hash": b}
            )
        elif a is not None and b is None:
            out.append(
                {"unit_key": unit_key, "change_type": "removed", "from_hash": a, "to_hash": None}
            )
        elif a != b:
            out.append(
                {"unit_key": unit_key, "change_type": "modified", "from_hash": a, "to_hash": b}
            )
    return out


def _compute_spec_hash_from_units(unit_hashes: dict) -> str:
    return _sha256_hex(_canon(unit_hashes))


def main():
    p = argparse.ArgumentParser()
    p.add_argument(
        "--working-spec",
        default="PM_Agent/state/working_spec.json",
        help="Working Spec JSON path",
    )
    p.add_argument(
        "--state",
        default="PM_Agent/state/prd_write_state.json",
        help="PRD write state JSON path",
    )
    p.add_argument(
        "--reset-baseline",
        action="store_true",
        help="Reset baseline to current and clear pending/current",
    )
    args = p.parse_args()

    root = Path.cwd()
    working_spec_path = root / args.working_spec
    state_path = root / args.state

    working_spec = _load_json(working_spec_path)
    unit_def_version = 1

    if state_path.exists():
        state = _load_json(state_path)
    else:
        state = {
            "schema_version": 1,
            "unit_def_version": unit_def_version,
            "paths": {
                "working_spec": args.working_spec.replace("\\", "/"),
                "prd": "PRD/prd.md",
                "changes": "PRD/changes.md",
            },
            "baseline": {
                "set_at": None,
                "working_spec_last_updated": None,
                "spec_hash": None,
                "unit_hashes": {},
            },
            "current": {
                "computed_at": None,
                "working_spec_last_updated": None,
                "spec_hash": None,
                "unit_hashes": {},
            },
            "pending": {"updated_at": None, "units": []},
        }

    state["schema_version"] = 1
    state["unit_def_version"] = unit_def_version

    current_unit_hashes = _compute_unit_hashes(working_spec, unit_def_version)
    current_spec_hash = _compute_spec_hash_from_units(current_unit_hashes)

    current_block = {
        "computed_at": _now_str(),
        "working_spec_last_updated": (working_spec.get("meta", {}) or {}).get("last_updated"),
        "spec_hash": current_spec_hash,
        "unit_hashes": current_unit_hashes,
    }

    baseline = state.get("baseline", {}) or {}
    baseline_unit_hashes = baseline.get("unit_hashes", {}) or {}
    baseline_spec_hash = baseline.get("spec_hash")

    if args.reset_baseline or not baseline_spec_hash or not baseline_unit_hashes:
        state["baseline"] = {
            "set_at": current_block["computed_at"],
            "working_spec_last_updated": current_block["working_spec_last_updated"],
            "spec_hash": current_block["spec_hash"],
            "unit_hashes": current_block["unit_hashes"],
        }
        state["current"] = {
            "computed_at": None,
            "working_spec_last_updated": None,
            "spec_hash": None,
            "unit_hashes": {},
        }
        state["pending"] = {"updated_at": current_block["computed_at"], "units": []}
        _write_json(state_path, state)
        print("OK reset baseline")
        print("computed_at=", current_block["computed_at"])
        print("spec_hash=", current_block["spec_hash"])
        print("pending.units= 0")
        return

    pending_units = _diff_units(baseline_unit_hashes, current_unit_hashes)

    state["current"] = current_block
    state["pending"] = {"updated_at": current_block["computed_at"], "units": pending_units}
    _write_json(state_path, state)
    print("OK updated state, pending_units=", len(pending_units))
    print("computed_at=", current_block["computed_at"])
    print("spec_hash=", current_block["spec_hash"])
    if pending_units:
        print("pending.units:")
        for u in pending_units:
            print(
                "-",
                u.get("unit_key"),
                u.get("change_type"),
                "from=",
                u.get("from_hash"),
                "to=",
                u.get("to_hash"),
            )


if __name__ == "__main__":
    main()

