# 0952F_R2 Existing Workbench Runtime Integration Smoke Report

## 1. Previous Status

```text
0952F_R1_EXISTING_WORKBENCH_RUNTIME_INTEGRATION_SPIKE=PASS
final_status=EXISTING_WORKBENCH_RUNTIME_INJECTION_READY
```

0952F_R2 is browser smoke only. It opened the existing Xiaobei Workbench entry:

```text
frontend/workbench/index.html
http://127.0.0.1:8082/frontend/workbench/index.html
```

No provider, backend route, endpoint, memory, Feishu, scoring, export, deployment, or seal action was performed.

## 2. Browser Evidence

The browser smoke loaded the existing workbench page through the local static server and captured:

```text
docs/audit/screenshots/0952F_R2_existing_workbench_runtime_integration_smoke.png
docs/audit/screenshots/0952F_R2_smoke_browser_evidence.json
docs/audit/screenshots/0952F_R2_smoke_dom_card_count.json
docs/audit/screenshots/0952F_R2_smoke_dom_after_expand.json
```

The page title was:

```text
小备工作台 v1.5.3
```

## 3. Passed Smoke Items

The following browser checks passed:

```text
prototype_loader_present=true
fixture_loaded=true
adapter_loaded=true
standalone_page_used=false
old_standalone_page_reference=false
existing_runtime_client_detected=true
existing_dynamic_cards_detected=true
existing_message_renderer_detected=true
component_grid_updated=true
runtime_state_0952f_card_count=12
dom_0952f_action_card_count=12
chat_stream_updated=true
chat_stream_followup_visible=true
action_event_log_updated=true
teacher_action_smoke_passed=true
regenerate_blocked_prototype_visible=true
```

Teacher action smoke clicked:

```text
采纳
追问
重生成
```

The runtime action event evidence included:

```text
teacher_card_action:采纳
teacher_card_action:追问
teacher_card_action:regenerate_blocked_prototype
```

The regenerate action was blocked as:

```text
regenerate_blocked_prototype
```

and did not call provider.

## 4. Failed Smoke Item

The required visible componentGrid acceptance item did not pass.

Evidence:

```text
runtime_state_0952f_card_count=12
dom_0952f_action_card_count=12
component_grid_visible_0952f_card_count=0
```

The existing `componentGrid` remained visually on the default candidate modification component rather than showing the 12 0952F_R1 card titles. Expanding additional work cards did not make the 0952F_R1 titles visible.

Therefore, 0952F_R2 cannot be honestly marked as smoke pass.

## 5. Boundary Results

The smoke preserved the safety boundary:

```text
provider_called=false
new_generation_performed=false
runner_executed=false
endpoint_created=false
backend_modified=false
memory_read=false
memory_write=false
feishu_writeback=false
formal_scoring=false
formal_export=false
database_write=false
server_deploy=false
seal_performed=false
seal_allowed=false
frontend_source_modified=false
index_html_modified_in_0952F_R2=false
```

The page did make unrelated existing workbench `/api/workbench/...` status/candidate requests from pre-existing workbench code, but 0952F_R2 did not add provider/backend/memory behavior and did not create any endpoint.

## 6. Final Status

```text
0952F_R2_EXISTING_WORKBENCH_RUNTIME_INTEGRATION_SMOKE = HOLD_COMPONENT_GRID_VISIBLE_CARD_INJECTION
NEXT_STAGE = 0952F_R2_R1_EXISTING_WORKBENCH_COMPONENT_GRID_VISIBLE_INJECTION_FIX
```

Do not seal. Do not enter teacher review until the existing componentGrid visibly renders the 12 0952F_R1 cards.
