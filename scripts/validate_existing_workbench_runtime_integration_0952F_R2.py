import argparse
import json
import zipfile
from pathlib import Path


SUCCESS = "ALL_0952F_R2_EXISTING_WORKBENCH_RUNTIME_INTEGRATION_SMOKE_EVIDENCE_CHECKS_OK"


def require(condition, message):
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=None)
    args = parser.parse_args()
    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[1]

    required = [
        "docs/audit/existing_workbench_runtime_integration_0952F_R2_smoke_report.md",
        "docs/audit/existing_workbench_runtime_integration_0952F_R2_smoke_result.json",
        "docs/audit/existing_workbench_runtime_integration_0952F_R2_smoke_checklist.json",
        "docs/audit/screenshots/0952F_R2_existing_workbench_runtime_integration_smoke.png",
        "docs/audit/screenshots/0952F_R2_smoke_browser_evidence.json",
        "docs/audit/screenshots/0952F_R2_smoke_dom_card_count.json",
        "docs/audit/screenshots/0952F_R2_smoke_dom_after_expand.json",
        "docs/audit/screenshots/0952F_R2_existing_workbench_runtime_integration_after_expand.png",
        "scripts/validate_existing_workbench_runtime_integration_0952F_R2.py",
        "docs/audit_packages/existing_workbench_runtime_integration_0952F_R2_manifest.json",
    ]
    for rel in required:
        path = root / rel
        require(path.exists(), f"missing file: {rel}")
        require(path.stat().st_size > 0, f"empty file: {rel}")

    result = load_json(root / "docs/audit/existing_workbench_runtime_integration_0952F_R2_smoke_result.json")
    checklist = load_json(root / "docs/audit/existing_workbench_runtime_integration_0952F_R2_smoke_checklist.json")
    browser = load_json(root / "docs/audit/screenshots/0952F_R2_smoke_browser_evidence.json")
    dom = load_json(root / "docs/audit/screenshots/0952F_R2_smoke_dom_card_count.json")
    expanded = load_json(root / "docs/audit/screenshots/0952F_R2_smoke_dom_after_expand.json")
    manifest = load_json(root / "docs/audit_packages/existing_workbench_runtime_integration_0952F_R2_manifest.json")

    require(result.get("stage_id") == "0952F_R2_EXISTING_WORKBENCH_RUNTIME_INTEGRATION_SMOKE", "stage_id mismatch")
    require(result.get("stage_type") == "browser_smoke_only", "stage_type mismatch")
    require(result.get("previous_status") == "PASS", "previous_status mismatch")
    require(result.get("target_entry") == "frontend/workbench/index.html", "target_entry mismatch")

    true_fields = [
        "browser_opened",
        "prototype_loader_present",
        "fixture_loaded",
        "adapter_loaded",
        "existing_runtime_client_detected",
        "existing_dynamic_cards_detected",
        "existing_message_renderer_detected",
        "component_grid_updated",
        "chat_stream_updated",
        "chat_stream_followup_visible",
        "action_event_log_updated",
        "teacher_action_smoke_passed",
        "regenerate_blocked_prototype_visible",
    ]
    for field in true_fields:
        require(result.get(field) is True, f"{field} must be true")

    false_fields = [
        "standalone_page_used",
        "old_standalone_page_reference",
        "provider_called",
        "new_generation_performed",
        "runner_executed",
        "endpoint_created",
        "backend_modified",
        "memory_read",
        "memory_write",
        "feishu_writeback",
        "formal_scoring",
        "formal_export",
        "database_write",
        "server_deploy",
        "seal_performed",
        "seal_allowed",
        "frontend_source_modified",
        "index_html_modified_in_0952F_R2",
    ]
    for field in false_fields:
        require(result.get(field) is False, f"{field} must be false")

    require(result.get("runtime_state_0952f_card_count") == 12, "runtime state card count must be 12")
    require(result.get("dom_0952f_action_card_count") == 12, "DOM action card count must be 12")
    require(result.get("component_grid_visible_0952f_card_count") == 0, "visible componentGrid count should record the observed failure")
    require(result.get("final_status") == "HOLD_COMPONENT_GRID_VISIBLE_CARD_INJECTION", "final_status must be HOLD")
    require(result.get("recommended_next_stage") == "0952F_R2_R1_EXISTING_WORKBENCH_COMPONENT_GRID_VISIBLE_INJECTION_FIX", "next stage mismatch")
    require(checklist.get("component_grid_visible_card_count_12") is False, "checklist must record visible card failure")
    require(dom.get("stateCardCount") == 12, "dom evidence stateCardCount mismatch")
    require(dom.get("buttonUniqueCardCount") == 12, "dom evidence buttonUniqueCardCount mismatch")
    require(expanded.get("visibleTitleCount") == 0, "expanded evidence visibleTitleCount mismatch")

    events = browser.get("after", {}).get("actionEvents", [])
    serialized = json.dumps(events, ensure_ascii=False)
    require("teacher_card_action" in serialized, "teacher_card_action evidence missing")
    require("regenerate_blocked_prototype" in serialized, "regenerate_blocked_prototype evidence missing")
    require("provider_called\": false" in serialized or '"provider_called": false' in serialized, "provider_called false evidence missing")

    zip_path = root / "docs/audit_packages/existing_workbench_runtime_integration_0952F_R2.zip"
    if zip_path.exists():
        with zipfile.ZipFile(zip_path, "r") as zf:
            zip_entries = zf.namelist()
        manifest_entries = list(manifest.get("entries") or [])
        require(sorted(zip_entries) == sorted(manifest_entries), "ZIP manifest entries do not align")
        forbidden_prefixes = [
            "frontend/workbench/index.html",
            "frontend/workbench/agent_output_to_existing_workbench_adapter_0952F_R1.js",
            "frontend/workbench/fixtures/agent_output_existing_workbench_fixture_0952F_R1.js",
            "backend/",
            "provider/",
            "memory/",
            "endpoint/",
            "server/",
        ]
        for entry in zip_entries:
            require("\\" not in entry, f"backslash path in ZIP: {entry}")
            require(not entry.startswith("/") and not (len(entry) > 1 and entry[1] == ":"), f"absolute path in ZIP: {entry}")
            require(".." not in Path(entry).parts, f"parent traversal in ZIP: {entry}")
            lowered = entry.lower()
            require(".env" not in lowered and "token" not in lowered and "secret" not in lowered, f"sensitive-looking entry in ZIP: {entry}")
            require(not any(entry == p or entry.startswith(p) for p in forbidden_prefixes), f"forbidden source entry in ZIP: {entry}")
        print("ZIP_PACKAGE_PRESENT=true")
        print(f"ZIP_ENTRY_COUNT={len(zip_entries)}")
    else:
        print("ZIP_PACKAGE_PRESENT=false")

    print(SUCCESS)
    print(f"FINAL_STATUS={result.get('final_status')}")
    print(f"RECOMMENDED_NEXT_STAGE={result.get('recommended_next_stage')}")


if __name__ == "__main__":
    main()
