# 0952F_R2 GPT Review Area

This public repository contains the 0952F_R2 browser-smoke audit package and extracted evidence.

## Stage

```text
0952F_R2_EXISTING_WORKBENCH_RUNTIME_INTEGRATION_SMOKE
stage_type=browser_smoke_only
```

## Current Result

```text
FINAL_STATUS=HOLD_COMPONENT_GRID_VISIBLE_CARD_INJECTION
RECOMMENDED_NEXT_STAGE=0952F_R2_R1_EXISTING_WORKBENCH_COMPONENT_GRID_VISIBLE_INJECTION_FIX
```

## Human Summary

The browser smoke confirms that the existing workbench entry loads the 0952F_R1 prototype loader, fixture, adapter, runtime client, dynamic cards layer, and message renderer.

It also confirms:

```text
runtime_state_0952f_card_count=12
dom_0952f_action_card_count=12
chat_stream_followup_visible=true
teacher_action_smoke_passed=true
regenerate_blocked_prototype_visible=true
provider/backend/memory/Feishu/scoring/export/deploy/seal=false
```

But the smoke does not pass because the existing visible componentGrid does not show the 12 0952F_R1 card titles:

```text
component_grid_visible_0952f_card_count=0
```

So this package is a HOLD evidence package, not a PASS package.

## Suggested Reading Order

1. `docs/audit/existing_workbench_runtime_integration_0952F_R2_smoke_report.md`
2. `docs/audit/existing_workbench_runtime_integration_0952F_R2_smoke_result.json`
3. `docs/audit/existing_workbench_runtime_integration_0952F_R2_smoke_checklist.json`
4. `docs/audit/screenshots/0952F_R2_smoke_browser_evidence.json`
5. `docs/audit/screenshots/0952F_R2_smoke_dom_card_count.json`
6. `docs/audit/screenshots/0952F_R2_smoke_dom_after_expand.json`
7. `scripts/validate_existing_workbench_runtime_integration_0952F_R2.py`
8. `package/existing_workbench_runtime_integration_0952F_R2.zip`

## Validator Output

```text
ZIP_PACKAGE_PRESENT=true
ZIP_ENTRY_COUNT=10
ALL_0952F_R2_EXISTING_WORKBENCH_RUNTIME_INTEGRATION_SMOKE_EVIDENCE_CHECKS_OK
FINAL_STATUS=HOLD_COMPONENT_GRID_VISIBLE_CARD_INJECTION
RECOMMENDED_NEXT_STAGE=0952F_R2_R1_EXISTING_WORKBENCH_COMPONENT_GRID_VISIBLE_INJECTION_FIX
```
