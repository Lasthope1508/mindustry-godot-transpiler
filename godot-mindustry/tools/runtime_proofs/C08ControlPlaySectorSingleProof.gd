extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Control.playSector(Sector) (N2737, core/src/mindustry/core/Control.java)
	var sector_desc: Dictionary = {"id": 7}
	var r: Dictionary = state.source_control_play_sector_single_state(sector_desc)
	proof["control_play_sector_single_delegate"] = r.get("delegate") == "play_sector"
	proof["control_play_sector_single_origin_identity"] = is_same(r.get("origin"), sector_desc)
	proof["control_play_sector_single_sector_identity"] = is_same(r.get("sector"), sector_desc)
	proof["control_play_sector_single_same_object"] = is_same(r.get("origin"), r.get("sector"))
	proof["control_play_sector_single_null"] = state.source_control_play_sector_single_state(null).get("origin") == null
	proof["control_play_sector_single_shape"] = r.keys() == ["delegate", "origin", "sector"]
	var two: Dictionary = state.source_control_play_sector_state(sector_desc, sector_desc)
	proof["control_play_sector_single_matches_two_arg"] = two.get("origin") == r.get("origin") and two.get("sector") == r.get("sector")
	proof["control_play_sector_single_origin_not_null"] = r.get("origin") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlPlaySectorSingleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
