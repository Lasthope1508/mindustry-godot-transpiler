extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.getWhitelisted() (N2614):
	# Administration.java:455-456:
	# public Seq<PlayerInfo> getWhitelisted(){
	# return playerInfo.values().toSeq().select(p -> isWhitelisted(p.id, p.adminUsid));
	# Frame: precomputed values in, result
	# envelope out -- no live object, stream
	# or strategy is called from GD.
	var infos: Array = [
		{"id": "a", "whitelisted": true},
		{"id": "b", "whitelisted": false},
		{"id": "c", "whitelisted": true},
	]
	var result: Dictionary = state.source_administration_get_whitelisted_state(infos)
	proof["get_whitelisted_selects_only_whitelisted"] = result.get("whitelisted", []).map(func(info): return info.get("id")) == ["a", "c"]
	var none: Dictionary = state.source_administration_get_whitelisted_state([{"id": "x", "whitelisted": false}])
	proof["get_whitelisted_empty_when_none_whitelisted"] = none.get("whitelisted", []).is_empty()
	var all_infos: Dictionary = state.source_administration_get_whitelisted_state([{"id": "x", "whitelisted": true}, {"id": "y", "whitelisted": true}])
	proof["get_whitelisted_all_when_all_whitelisted"] = all_infos.get("whitelisted", []).size() == 2
	var reversed_infos: Array = [{"id": "c", "whitelisted": true}, {"id": "a", "whitelisted": true}]
	var ordered: Dictionary = state.source_administration_get_whitelisted_state(reversed_infos)
	proof["get_whitelisted_preserves_order"] = ordered.get("whitelisted", []).map(func(info): return info.get("id")) == ["c", "a"]
	proof["get_whitelisted_returns_one_key_envelope"] = result.size() == 1 and result.has("whitelisted")
	proof["get_whitelisted_result_has_whitelisted_key"] = result.has("whitelisted")
	var again: Dictionary = state.source_administration_get_whitelisted_state(infos)
	proof["get_whitelisted_deterministic"] = again == result
	var third: Dictionary = state.source_administration_get_whitelisted_state(infos)
	proof["get_whitelisted_stateless_across_calls"] = third == result
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationGetWhitelistedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
