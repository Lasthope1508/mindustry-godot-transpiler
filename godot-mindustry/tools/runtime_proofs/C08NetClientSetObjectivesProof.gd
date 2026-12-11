extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.setObjectives(MapObjectives) (N2691): core/src/mindustry/core/NetClient.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var objectives_token: Array = ["obj_a"]
	var rules: Dictionary = {"objectives": "old_objectives", "waves": 3}
	var replaced: Dictionary = state.source_net_client_set_objectives_state(rules, objectives_token).get("rules")
	proof["set_objectives_replaces"] = replaced.get("objectives") == objectives_token
	proof["set_objectives_identity"] = is_same(replaced.get("objectives"), objectives_token)
	proof["set_objectives_keeps_others"] = replaced.get("waves") == 3 and replaced.size() == 2
	proof["set_objectives_input_unmutated"] = rules.get("objectives") == "old_objectives"
	var nulled: Dictionary = state.source_net_client_set_objectives_state(rules, null).get("rules")
	proof["set_objectives_null"] = nulled.has("objectives") and nulled.get("objectives") == null
	proof["set_objectives_result_is_new"] = not is_same(replaced, rules)
	proof["set_objectives_empty_rules"] = state.source_net_client_set_objectives_state({}, objectives_token).get("rules").get("objectives") == objectives_token
	proof["set_objectives_one_key"] = state.source_net_client_set_objectives_state(rules, objectives_token).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSetObjectivesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
