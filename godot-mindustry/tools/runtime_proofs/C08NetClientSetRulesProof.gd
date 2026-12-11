extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- NetClient.setRules(Rules) (N2691): core/src/mindustry/core/NetClient.java
	# Frame inputs are precomputed (see the register script);
	# the proof drives the pure function with synthetic frames.

	var rules_token: Dictionary = {"waves": 3}
	var st: Dictionary = {"rules": "old_rules", "wave": 7}
	var replaced: Dictionary = state.source_net_client_set_rules_state(st, rules_token).get("state")
	proof["set_rules_replaces"] = replaced.get("rules") == rules_token
	proof["set_rules_identity"] = is_same(replaced.get("rules"), rules_token)
	proof["set_rules_keeps_others"] = replaced.get("wave") == 7 and replaced.size() == 2
	proof["set_rules_input_unmutated"] = st.get("rules") == "old_rules"
	var nulled: Dictionary = state.source_net_client_set_rules_state(st, null).get("state")
	proof["set_rules_null"] = nulled.has("rules") and nulled.get("rules") == null
	proof["set_rules_result_is_new"] = not is_same(replaced, st)
	proof["set_rules_empty_state"] = state.source_net_client_set_rules_state({}, rules_token).get("state").get("rules") == rules_token
	proof["set_rules_one_key"] = state.source_net_client_set_rules_state(st, rules_token).size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSetRulesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
