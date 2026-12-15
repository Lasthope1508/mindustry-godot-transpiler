extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base: Dictionary = {"planet": "serpulo", "marker": 7}
	var parsed: Dictionary = {"planet": "serpulo", "has_scorching": true, "spawns_empty": true, "spawns": []}
	var tags: Dictionary = {"rules": "{teams:{2:{infiniteAmmo:true}},waves:1}"}
	var r: Dictionary = state.source_map_rules_with_rules_state(tags, base, parsed, false, "", [{"type": "dagger"}])
	proof["hack_substring_removed"] = r.get("replaced_string") == "{waves:1}"
	proof["serpulo_scorching_erekir"] = r.get("rules").get("planet") == "erekir"
	proof["empty_spawns_waves"] = r.get("rules").get("spawns") == [{"type": "dagger"}]
	proof["base_passed_identity"] = r.get("ops")[0] == ["jsonio_read", "Rules", base, "{waves:1}"]
	var def: Dictionary = state.source_map_rules_with_rules_state({}, base, {"planet": null, "has_scorching": false, "spawns_empty": false, "spawns": [{"type": "crawler"}]}, false, "", [])
	proof["default_empty_object"] = def.get("replaced_string") == "{}"
	proof["null_planet_serpulo"] = def.get("rules").get("planet") == "serpulo"
	proof["nonempty_spawns_kept"] = def.get("rules").get("spawns") == [{"type": "crawler"}]
	var caught: Dictionary = state.source_map_rules_with_rules_state(tags, base, null, true, "parseerr", [])
	proof["throw_fresh_rules"] = caught.get("caught") == true and caught.get("rules").get("fresh") == true and ["log_err", "parseerr"] in caught.get("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapRulesWithRulesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
