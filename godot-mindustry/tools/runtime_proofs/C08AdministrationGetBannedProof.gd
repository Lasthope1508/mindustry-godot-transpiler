extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.getBanned() (N2660):
	# Administration.java:307-314:
	# public Seq<PlayerInfo> getBanned(){
	# Seq<PlayerInfo> result = new Seq<>();
	# for(PlayerInfo info : playerInfo.values()){
	# if(info.banned){
	# result.add(info);
	# }
	# }
	# return result;
	# }
	# Frame (C8-30 SLOT-B9): the frame supplies the playerInfo
	# values snapshot as player_infos, each entry carrying its
	# banned flag; the GD function only applies the select.
	var infos: Array = [
		{"id": "a", "last_name": "Alice", "admin": true, "banned": false},
		{"id": "b", "last_name": "Bob", "admin": false, "banned": true},
		{"id": "c", "last_name": "Carol", "admin": true, "banned": true},
	]
	var result: Dictionary = state.source_administration_get_banned_state(infos)
	proof["banned_filters_by_banned_flag"] = result.get("banned", []) == [infos[1], infos[2]]
	var empty: Dictionary = state.source_administration_get_banned_state([{"id": "x", "banned": false}])
	proof["banned_empty_when_none_banned"] = empty.get("banned", [1]).is_empty()
	proof["banned_returns_one_key_envelope"] = result.size() == 1 and result.has("banned")
	proof["banned_result_has_banned_key"] = result.has("banned")
	var again: Dictionary = state.source_administration_get_banned_state(infos)
	proof["banned_deterministic"] = again == result
	var third: Dictionary = state.source_administration_get_banned_state(infos)
	proof["banned_stateless_across_calls"] = third == result
	proof["banned_output_is_array"] = typeof(result.get("banned")) == TYPE_ARRAY
	proof["banned_envelope_keys_exact"] = result.keys() == ["banned"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationGetBannedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
