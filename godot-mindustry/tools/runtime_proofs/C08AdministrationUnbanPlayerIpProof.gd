extends Node
const administration := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")
func _ready() -> void:
	var proof := {}
	var infos := {"a": {"ips": ["X"], "banned": true, "other": 42}, "b": {"ips": ["X"], "banned": false}, "c": {"ips": ["x"], "banned": true}}
	var bans := ["before", "X", "after", "X"]
	var s := {"player_info": infos, "banned_ips": bans, "modified": false, "other": "kept"}
	var result: Dictionary = administration.source_administration_unban_player_ip_state("X", s)
	proof["found_return"] = result.unbanned == true
	proof["all_matching_infos_cleared"] = not infos.a.banned and not infos.b.banned
	proof["case_sensitive_nonmatch"] = infos.c.banned == true
	proof["only_first_duplicate_removed"] = bans == ["before", "after", "X"]
	proof["array_identity"] = is_same(s.banned_ips, bans)
	proof["state_identity"] = is_same(result.state, s)
	proof["other_fields_preserved"] = infos.a.other == 42 and s.other == "kept"
	proof["found_saves_and_event_marker"] = s.modified and result.event_fired
	var absent := {"player_info": {}, "banned_ips": [], "modified": false}
	var no: Dictionary = administration.source_administration_unban_player_ip_state("missing", absent)
	proof["absent_no_save_event"] = not no.unbanned and not no.event_fired and not absent.modified
	var used := {"player_info": {"u": {"ips": ["used"], "banned": false}}, "banned_ips": [], "modified": false}
	var used_result: Dictionary = administration.source_administration_unban_player_ip_state("used", used)
	proof["history_match_found_even_if_not_banned"] = used_result.unbanned and used.modified
	var prior := {"player_info": {}, "banned_ips": [], "modified": true}
	administration.source_administration_unban_player_ip_state("missing", prior)
	proof["prior_modified_preserved"] = prior.modified
	var check: Dictionary = registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = check.errors.is_empty()
	proof["one_headquarter_per_ssot"] = check.one_headquarter_per_ssot
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationUnbanPlayerIpProof", proof)
	if "--headless" in OS.get_cmdline_args(): get_tree().quit(proof_state.exit_code(proof))
