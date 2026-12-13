extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Control.playNewSector(Sector, Sector, WorldReloader) (N2737, core/src/mindustry/core/Control.java)
	var origin_desc: Dictionary = {"id": 3}
	var sector_desc: Dictionary = {"id": 7}
	var reloader_desc: Dictionary = {"kind": "reloader"}
	var r: Dictionary = state.source_control_play_new_sector_state(origin_desc, sector_desc, reloader_desc)
	proof["control_play_new_sector_delegate"] = r.get("delegate") == "play_new_sector"
	proof["control_play_new_sector_origin_identity"] = is_same(r.get("origin"), origin_desc)
	proof["control_play_new_sector_sector_identity"] = is_same(r.get("sector"), sector_desc)
	proof["control_play_new_sector_reloader_identity"] = is_same(r.get("reloader"), reloader_desc)
	proof["control_play_new_sector_params_new"] = r.get("params_new") == true
	proof["control_play_new_sector_before_play_null"] = r.get("before_play") == null
	proof["control_play_new_sector_null_origin"] = state.source_control_play_new_sector_state(null, sector_desc, reloader_desc).get("origin") == null
	proof["control_play_new_sector_shape"] = r.keys() == ["delegate", "origin", "sector", "reloader", "params_new", "before_play"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlPlayNewSectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
