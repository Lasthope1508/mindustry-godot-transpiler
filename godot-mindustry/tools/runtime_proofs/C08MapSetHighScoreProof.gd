extends Node

const state := preload("res://src/game/SourceMapState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var tags: Dictionary = {"steamid": "7656"}
	var r: Dictionary = state.source_map_set_high_score_state("desert", tags, 1200)
	proof["key_with_steamid"] = r.get("settings_key") == "hiscoredesert7656"
	var r2: Dictionary = state.source_map_set_high_score_state("desert", {}, 5)
	proof["key_no_steamid"] = r2.get("settings_key") == "hiscoredesert"
	proof["ops_put"] = r.get("ops") == [["settings_put", "hiscoredesert7656", 1200]]
	proof["score_echo"] = r.get("score") == 1200
	proof["negative_score"] = state.source_map_set_high_score_state("x", {}, -3).get("score") == -3
	proof["empty_name_key"] = state.source_map_set_high_score_state("", {"steamid": "9"}, 1).get("settings_key") == "hiscore9"
	proof["steamid_empty_tag"] = state.source_map_set_high_score_state("x", {"steamid": ""}, 1).get("settings_key") == "hiscorex"
	proof["tags_not_mutated"] = tags.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapSetHighScoreProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
