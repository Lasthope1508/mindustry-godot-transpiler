extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_class_tag_state("Rules", "mindustry.game.Rules")
	proof["json_first"] = r.get("ops")[0] == ["json", "add_class_tag", "Rules", "mindustry.game.Rules"]
	proof["json_base_second"] = r.get("ops")[1] == ["jsonBase", "add_class_tag", "Rules", "mindustry.game.Rules"]
	proof["both_registered"] = r.get("registered_on") == ["json", "jsonBase"]
	proof["completed"] = r.get("completed") == true and r.get("ops").size() == 2
	var e: Dictionary = state.source_json_io_class_tag_state("", "X")
	proof["empty_tag_kept"] = e.get("ops")[0][2] == "" and e.get("ops")[1][2] == ""
	proof["same_tag_both"] = r.get("ops")[0][2] == r.get("ops")[1][2]
	proof["same_type_both"] = r.get("ops")[0][3] == r.get("ops")[1][3]
	var f: Dictionary = state.source_json_io_class_tag_state("filter", "mindustry.maps.filters.NoiseFilter")
	proof["filter_tag"] = f.get("ops")[1][3] == "mindustry.maps.filters.NoiseFilter"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOClassTagProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
