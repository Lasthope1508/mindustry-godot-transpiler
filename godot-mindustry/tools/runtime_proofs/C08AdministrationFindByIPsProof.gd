extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.findByIPs(String) (N2660):
	# Administration.java:426-435:
	# public Seq<PlayerInfo> findByIPs(String ip){
	# Seq<PlayerInfo> result = new Seq<>();
	# for(PlayerInfo info : playerInfo.values()){
	# if(info.ips.contains(ip, false)){
	# result.add(info);
	# }
	# }
	# return result;
	# }
	# Frame (C8-30 SLOT-B9): each player_infos entry carries
	# its ips Array; GD applies the exact contains check.
	var infos: Array = [
		{"id": "p1", "ips": ["1.2.3.4", "10.0.0.1"]},
		{"id": "p2", "ips": ["5.6.7.8"]},
		{"id": "p3", "ips": ["1.2.3.4"]},
	]
	var result: Dictionary = state.source_administration_find_by_ips_state(infos, "1.2.3.4")
	proof["find_by_ips_matches_ip"] = result.get("found", []) == [infos[0], infos[2]]
	proof["find_by_ips_returns_all_matches"] = result.get("found", []).size() == 2
	var none: Dictionary = state.source_administration_find_by_ips_state(infos, "0.0.0.0")
	proof["find_by_ips_no_match_empty"] = none.get("found", [1]).is_empty()
	var again: Dictionary = state.source_administration_find_by_ips_state(infos, "1.2.3.4")
	proof["find_by_ips_deterministic"] = again == result
	var third: Dictionary = state.source_administration_find_by_ips_state(infos, "1.2.3.4")
	proof["find_by_ips_stateless_across_calls"] = third == result
	proof["find_by_ips_output_is_array"] = typeof(result.get("found")) == TYPE_ARRAY
	proof["find_by_ips_returns_one_key_envelope"] = result.size() == 1 and result.has("found")
	proof["find_by_ips_envelope_keys_exact"] = result.keys() == ["found"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationFindByIPsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
