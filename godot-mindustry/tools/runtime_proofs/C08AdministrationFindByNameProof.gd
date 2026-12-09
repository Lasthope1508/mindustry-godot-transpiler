extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.findByName(String) (N2660):
	# Administration.java:399-410:
	# public ObjectSet<PlayerInfo> findByName(String name){
	# ObjectSet<PlayerInfo> result = new ObjectSet<>();
	# for(PlayerInfo info : playerInfo.values()){
	# if(info.lastName.equalsIgnoreCase(name) || info.names.contains(name, false)
	# || Strings.stripColors(Strings.stripColors(info.lastName)).equals(name)
	# || info.ips.contains(name, false) || info.id.equals(name)){
	# result.add(info);
	# }
	# }
	# return result;
	# }
	# Frame (C8-30 SLOT-B9): each player_infos entry carries
	# id, last_name, last_name_stripped (stripColors twice,
	# precomputed), names and ips.
	var infos: Array = [
		{"id": "p1", "last_name": "Alice", "last_name_stripped": "Alice", "names": ["alice", "ally"], "ips": ["1.2.3.4"]},
		{"id": "p2", "last_name": "[red]Bob[]", "last_name_stripped": "Bob", "names": ["bobby"], "ips": ["5.6.7.8"]},
		{"id": "p3", "last_name": "Carol", "last_name_stripped": "Carol", "names": ["carol"], "ips": ["9.9.9.9"]},
	]
	var by_last: Dictionary = state.source_administration_find_by_name_state(infos, "ALICE")
	proof["find_by_name_matches_last_name_case_insensitive"] = by_last.get("found", []) == [infos[0]]
	var by_names: Dictionary = state.source_administration_find_by_name_state(infos, "bobby")
	proof["find_by_name_matches_names_list"] = by_names.get("found", []) == [infos[1]]
	var by_stripped: Dictionary = state.source_administration_find_by_name_state(infos, "Bob")
	proof["find_by_name_matches_stripped_last_name"] = by_stripped.get("found", []) == [infos[1]]
	var by_ip: Dictionary = state.source_administration_find_by_name_state(infos, "9.9.9.9")
	var by_id: Dictionary = state.source_administration_find_by_name_state(infos, "p1")
	proof["find_by_name_matches_ip_or_id"] = by_ip.get("found", []) == [infos[2]] and by_id.get("found", []) == [infos[0]]
	var none: Dictionary = state.source_administration_find_by_name_state(infos, "nobody")
	proof["find_by_name_no_match_empty"] = none.get("found", [1]).is_empty()
	var dup: Dictionary = state.source_administration_find_by_name_state([infos[0], infos[0]], "p1")
	proof["find_by_name_dedupes_by_id"] = dup.get("found", []).size() == 1
	var again: Dictionary = state.source_administration_find_by_name_state(infos, "ALICE")
	proof["find_by_name_deterministic"] = again == by_last
	proof["find_by_name_envelope_keys_exact"] = by_last.keys() == ["found"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationFindByNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
