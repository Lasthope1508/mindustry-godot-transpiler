extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Control.playSector(Sector, Sector) (N2737, core/src/mindustry/core/Control.java)
	var origin_desc: Dictionary = {"id": 3}
	var sector_desc: Dictionary = {"id": 7}
	var r: Dictionary = state.source_control_play_sector_state(origin_desc, sector_desc)
	proof["control_play_sector_delegate"] = r.get("delegate") == "play_sector_reloader"
	proof["control_play_sector_origin_identity"] = is_same(r.get("origin"), origin_desc)
	proof["control_play_sector_sector_identity"] = is_same(r.get("sector"), sector_desc)
	proof["control_play_sector_reloader_new"] = r.get("reloader_new") == true
	proof["control_play_sector_null_origin"] = state.source_control_play_sector_state(null, sector_desc).get("origin") == null
	proof["control_play_sector_distinct"] = not is_same(r.get("origin"), r.get("sector"))
	proof["control_play_sector_shape"] = r.keys() == ["delegate", "origin", "sector", "reloader_new"]
	proof["control_play_sector_reloader_bool"] = typeof(r.get("reloader_new")) == TYPE_BOOL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlPlaySectorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
