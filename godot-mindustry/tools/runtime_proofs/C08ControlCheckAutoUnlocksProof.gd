extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _node(name: String, content_unlocked: bool, has_parent: bool, parent_unlocked: bool, req: int, objectives: Array) -> Dictionary:
	return {"name": name, "unlocked": content_unlocked, "always_unlocked": false, "content_unlocked": content_unlocked, "has_parent": has_parent, "parent_unlocked": parent_unlocked, "requirements_count": req, "objectives_complete": objectives}


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Control.checkAutoUnlocks() (N2750, core/src/mindustry/core/Control.java)
	var nodes: Array = [
		_node("root", false, false, false, 0, []),
		_node("parent-locked", false, true, false, 0, []),
		_node("parent-open", false, true, true, 0, [true]),
		_node("needs-req", false, false, false, 2, []),
		_node("objective-open", false, false, false, 0, [true, false]),
		_node("already", true, false, false, 0, []),
	]
	var client: Dictionary = state.source_control_check_auto_unlocks_state(true, nodes)
	proof["check_net_client_early_return"] = client.get("visited") == 0 and client.get("unlocked_names").is_empty() and client.get("objectives_evaluated") == 0
	var r: Dictionary = state.source_control_check_auto_unlocks_state(false, nodes)
	var names: Array = r.get("unlocked_names")
	proof["check_root_no_req_unlocks"] = names.has("root")
	proof["check_parent_locked_blocks"] = not names.has("parent-locked")
	proof["check_parent_unlocked_unlocks"] = names.has("parent-open")
	proof["check_requirements_block"] = not names.has("needs-req")
	proof["check_incomplete_objective_blocks"] = not names.has("objective-open")
	proof["check_already_unlocked_skipped"] = not names.has("already") and r.get("visited") == 6
	# objectives leg reached only by root, parent-open, objective-open
	proof["check_objectives_short_circuit"] = r.get("objectives_evaluated") == 3 and names == ["root", "parent-open"] and r.get("unlock_results").size() == 2 and r.get("unlock_results")[0].get("unlock_event_fired") == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlCheckAutoUnlocksProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
