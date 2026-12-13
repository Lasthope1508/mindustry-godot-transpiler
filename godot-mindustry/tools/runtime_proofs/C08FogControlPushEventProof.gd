extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var ev: int = 10 | (20 << 16) | (5 << 32) | (3 << 48)
	var r: Dictionary = state.source_fog_control_push_event_state(ev, false, true, false, 3, [])
	proof["push_unpacks_event_fields"] = r.get("event_x") == 10 and r.get("event_y") == 20 and r.get("event_radius") == 5 and r.get("event_team") == 3
	proof["push_queues_and_handles_own_team"] = r.get("added") == true and r.get("handled") == true and r.get("static_events") == [ev]
	var other: Dictionary = state.source_fog_control_push_event_state(ev, false, true, false, 4, [])
	proof["push_other_team_not_handled"] = other.get("added") == true and other.get("handled") == false
	var skip: Dictionary = state.source_fog_control_push_event_state(ev, true, true, false, 3, [])
	proof["push_skip_render_not_handled"] = skip.get("added") == true and skip.get("handled") == false
	var head: Dictionary = state.source_fog_control_push_event_state(ev, false, true, true, 3, [])
	proof["push_headless_not_handled"] = head.get("added") == true and head.get("handled") == false
	var off: Dictionary = state.source_fog_control_push_event_state(ev, false, false, false, 3, [7])
	proof["push_no_static_fog_noop"] = off.get("added") == false and off.get("handled") == false and off.get("static_events") == [7]
	var q: Array = [7, 8]
	var app: Dictionary = state.source_fog_control_push_event_state(ev, false, true, false, 3, q)
	proof["push_appends_in_order"] = app.get("static_events") == [7, 8, ev]
	proof["push_input_queue_not_mutated"] = q == [7, 8]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlPushEventProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
