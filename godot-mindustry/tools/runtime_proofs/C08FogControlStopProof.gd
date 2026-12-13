extends Node

const state := preload("res://src/game/SourceGameState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_fog_control_stop_state(true, true, [11, 22], [33], 7, true)
	proof["stop_resets_cursor_and_fog"] = r.get("last_entity_update_index") == 0 and r.get("fog") == null and r.get("fog_present") == false
	proof["stop_clears_both_queues"] = r.get("static_events") == [] and r.get("dynamic_events") == []
	proof["stop_interrupts_both_threads"] = r.get("interrupted") == ["static", "dynamic"] and r.get("static_thread_present") == false and r.get("dynamic_thread_present") == false
	proof["stop_ops_java_order"] = r.get("ops") == ["reset_last_entity_update_index", "clear_fog", "clear_static_events", "interrupt_static_thread", "clear_static_thread", "clear_dynamic_events", "interrupt_dynamic_thread", "clear_dynamic_thread"]
	var none: Dictionary = state.source_fog_control_stop_state(false, false, [], [], 0, false)
	proof["stop_no_threads_no_interrupt"] = none.get("interrupted") == [] and none.get("ops") == ["reset_last_entity_update_index", "clear_fog", "clear_static_events", "clear_dynamic_events"]
	var st: Dictionary = state.source_fog_control_stop_state(true, false, [1], [2, 3], 5, true)
	proof["stop_static_only"] = st.get("interrupted") == ["static"] and st.get("dynamic_events") == []
	var dy: Dictionary = state.source_fog_control_stop_state(false, true, [1], [2], 5, false)
	proof["stop_dynamic_only"] = dy.get("interrupted") == ["dynamic"] and dy.get("static_events") == []
	var sq: Array = [11, 22]
	var dq: Array = [33]
	state.source_fog_control_stop_state(true, true, sq, dq, 7, true)
	proof["stop_inputs_not_mutated"] = sq == [11, 22] and dq == [33]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FogControlStopProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
