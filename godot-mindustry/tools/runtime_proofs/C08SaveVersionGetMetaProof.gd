extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var tags := {"version": "13", "saved": "1700000000000", "playtime": "3600000", "build": "146", "mapname": "groundZero", "wave": "7", "rules": "{\"waves\":true}"}
	var rules := {"token": "rules"}
	var matched := {"token": "map"}
	var mods: Array = ["mod-a"]
	var r: Dictionary = state.source_save_version_get_meta_state(999, tags, rules, matched, mods)
	var r2: Dictionary = state.source_save_version_get_meta_state(1, tags, rules, matched, mods)
	proof["length_skipped"] = r.get("ops")[0] == ["read_int_length"] and r.get("meta") == r2.get("meta")
	proof["string_map_second"] = r.get("ops")[1] == ["read_string_map"] and r.get("ops")[2][0] == "json_read_rules" and r.get("ops")[3] == ["construct_save_meta"]
	var meta: Dictionary = r.get("meta")
	proof["fields_parsed"] = meta.get("version") == 13 and meta.get("timestamp") == 1700000000000 and meta.get("time_played") == 3600000 and meta.get("build") == 146 and meta.get("wave") == 7
	var empty: Dictionary = state.source_save_version_get_meta_state(0, {}, rules, null, [])
	proof["defaults_zero"] = empty.get("meta").get("version") == 0 and empty.get("meta").get("timestamp") == 0 and empty.get("meta").get("wave") == 0 and empty.get("meta").get("mapname") == null
	var bad: Dictionary = state.source_save_version_get_meta_state(0, {"version": "x", "wave": ""}, rules, null, [])
	proof["invalid_zero"] = bad.get("meta").get("version") == 0 and bad.get("meta").get("wave") == 0
	proof["mapname_and_rules_text"] = meta.get("mapname") == "groundZero" and r.get("rules_text") == "{\"waves\":true}" and empty.get("rules_text") == "{}"
	proof["identity_tags_rules_map"] = is_same(meta.get("tags"), tags) and is_same(meta.get("rules"), rules) and is_same(meta.get("map"), matched) and is_same(meta.get("mods"), mods)
	proof["mods_default_text"] = r.get("mods_text") == "[]" and state.source_save_version_get_meta_state(0, {"mods": "[\"a\"]"}, rules, null, []).get("mods_text") == "[\"a\"]"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionGetMetaProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
