extends Node
const administration := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")
func _ready() -> void:
	var proof := {}
	var bans := ["x", "x", "y", "keep", "x"]
	var info := {"id": "u", "ips": ["x", "x", "y"], "banned": true, "other": 42}
	var infos := {"u": info, "other": {"ips": ["x"], "banned": true}}
	var s := {"player_info": infos, "banned_ips": bans, "modified": false}
	var result: Dictionary = administration.source_administration_unban_player_id_state("u", s)
	proof["found_return"] = result.unbanned == true
	proof["selected_info_cleared"] = not info.banned
	proof["other_info_unchanged"] = infos.other.banned == true
	proof["removeAll_one_match_per_input"] = bans == ["keep", "x"]
	proof["input_ips_preserved"] = info.ips == ["x", "x", "y"]
	proof["alias_identity"] = is_same(s.banned_ips, bans) and is_same(s.player_info.u, info)
	proof["state_identity"] = is_same(result.state, s)
	proof["other_fields_preserved"] = info.other == 42
	proof["found_saves_event_marker"] = s.modified and result.event_fired
	var existing := {"player_info": {"u": {"id": "u", "ips": ["x"], "banned": false}}, "banned_ips": ["x"], "modified": false}
	var no: Dictionary = administration.source_administration_unban_player_id_state("u", existing)
	proof["not_banned_no_save_or_remove"] = not no.unbanned and not no.event_fired and not existing.modified and existing.banned_ips == ["x"]
	var missing := {"player_info": {}, "banned_ips": [], "modified": false}
	var created: Dictionary = administration.source_administration_unban_player_id_state("missing", missing)
	proof["missing_created_before_guard"] = missing.player_info.has("missing") and missing.modified and not created.unbanned and not created.event_fired
	var check: Dictionary = registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = check.errors.is_empty()
	proof["one_headquarter_per_ssot"] = check.one_headquarter_per_ssot
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationUnbanPlayerIdProof", proof)
	if "--headless" in OS.get_cmdline_args(): get_tree().quit(proof_state.exit_code(proof))
