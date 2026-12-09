extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.searchNames(String) (N2660):
	# Administration.java:414-423:
	# public ObjectSet<PlayerInfo> searchNames(String name){
	# ObjectSet<PlayerInfo> result = new ObjectSet<>();
	# for(PlayerInfo info : playerInfo.values()){
	# if(info.names.contains(n -> n.toLowerCase().contains(name.toLowerCase()) || Strings.stripColors(n).trim().toLowerCase().contains(name))){
	# result.add(info);
	# }
	# }
	# return result;
	# }
	# Frame (C8-30 SLOT-B9): each player_infos entry carries
	# names_lower (each name lowercased, precomputed) and
	# names_stripped_lower (stripColors(n).trim().toLowerCase(),
	# precomputed). The second branch keeps the query as given.
	var infos: Array = [
		{"id": "p1", "names_lower": ["ally"], "names_stripped_lower": ["ally"]},
		{"id": "p2", "names_lower": ["al[red]ice"], "names_stripped_lower": ["alice"]},
		{"id": "p3", "names_lower": ["carol"], "names_stripped_lower": ["carol"]},
	]
	var sub: Dictionary = state.source_administration_search_names_state(infos, "all")
	proof["search_names_matches_substring_lower"] = sub.get("found", []) == [infos[0]]
	var stripped: Dictionary = state.source_administration_search_names_state(infos, "lice")
	proof["search_names_matches_stripped_lower"] = stripped.get("found", []) == [infos[1]]
	var upper: Dictionary = state.source_administration_search_names_state(infos, "ALL")
	proof["search_names_case_insensitive_query"] = upper.get("found", []) == [infos[0]]
	var kept: Dictionary = state.source_administration_search_names_state(infos, "LICE")
	proof["search_names_second_branch_keeps_query_case"] = kept.get("found", [1]).is_empty()
	var none: Dictionary = state.source_administration_search_names_state(infos, "zzz")
	proof["search_names_no_match_empty"] = none.get("found", [1]).is_empty()
	var dup: Dictionary = state.source_administration_search_names_state([infos[0], infos[0]], "all")
	proof["search_names_dedupes_by_id"] = dup.get("found", []).size() == 1
	var again: Dictionary = state.source_administration_search_names_state(infos, "all")
	proof["search_names_deterministic"] = again == sub
	proof["search_names_envelope_keys_exact"] = sub.keys() == ["found"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationSearchNamesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
