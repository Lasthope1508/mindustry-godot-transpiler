extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var map: Dictionary = {"wave": "7", "tick": "12.5", "stats": "{\"a\":1}", "playerteam": "258", "viewpos": "(3,4)", "controlledType": "dagger", "controlGroups": "[1]"}
	var r: Dictionary = state.source_save_version_read_meta_state(map, 600.0, {"s": 1}, {"planet": "serpulo"}, {"l": 2}, true, ["spawn"], {"sector": "groundZero"}, "serpulo", true, false, "dagger", 1, false, [[1]], 1, null)
	proof["wave_tick_parse"] = r.get("wave") == 7 and r.get("tick") == 12.5
	proof["wavetime_default"] = r.get("wavetime") == 600.0
	proof["json_callee_texts"] = r.get("ops").has(["json_read_stats", "{\"a\":1}"]) and r.get("ops").has(["json_read_rules", "{}"]) and r.get("ops").has(["json_read_locales", "{}"])
	proof["spawns_replaced"] = r.get("spawns_replaced") == true and r.get("rules").get("spawns") == ["spawn"]
	proof["sector_apply_rules"] = r.get("ops").has(["apply_rules", {"sector": "groundZero"}]) and r.get("sector") == {"sector": "groundZero"}
	proof["planet_replace"] = r.get("planet") == "erekir"
	proof["headless_skips_player"] = state.source_save_version_read_meta_state({}, 10.0, null, {}, null, false, null, null, "erekir", false, true, null, 1, false, null, 0, null).get("player_team_id") == -1
	proof["map_fallback"] = r.get("map") == {"name": "Unknown", "width": 1, "height": 1} and r.get("map_name_lookup") == "\\\\\\"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveVersionReadMetaProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
