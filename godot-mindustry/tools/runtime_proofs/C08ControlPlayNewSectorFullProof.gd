extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Control.playNewSector full 5-arg (N2752): descriptor ops in exact
	# Java order; attempts incremented in GD; beforePlay only when
	# non-null; WorldReloader is descriptor-only (Windows Tier C).
	var origin := {"name": "origin"}
	var sector := {"name": "sector"}
	var reloader := {"name": "reloader"}
	var params := {"name": "params"}
	var before := {"name": "before"}
	var r0: Dictionary = state.source_control_play_new_sector_full_state(origin, sector, reloader, params, before, 2)
	var ops0: Array = r0.get("ops", [])
	proof["full_ops_java_order"] = ops0.size() == 13 and ops0[0] == ["reloader_begin"] and ops0[1][0] == "load_sector" and ops0[2][0] == "rules_sector" and ops0[3][0] == "info_origin" and ops0[4][0] == "info_destination" and ops0[5] == ["attempts", 3] and ops0[6] == ["before_play"] and ops0[7] == ["logic_play"] and ops0[8][0] == "save_sector" and ops0[9][0] == "sector_launch_event" and ops0[10] == ["new_game_trigger"] and ops0[11] == ["reloader_end"] and ops0[12] == ["state_playing"]
	proof["full_attempts_incremented"] = r0.get("attempts") == 3
	proof["full_sector_identity"] = is_same(ops0[1][1], sector) and is_same(ops0[2][1], sector) and is_same(ops0[8][1], sector) and is_same(ops0[9][1], sector) and is_same(r0.get("sector"), sector)
	proof["full_origin_destination_same"] = is_same(ops0[3][1], origin) and is_same(ops0[4][1], origin) and is_same(r0.get("origin"), origin)
	proof["full_params_identity"] = is_same(ops0[1][2], params)
	var r1: Dictionary = state.source_control_play_new_sector_full_state(null, sector, reloader, params, null, 0)
	var ops1: Array = r1.get("ops", [])
	proof["full_null_before_play_skipped"] = ops1.size() == 12 and not ops1.has(["before_play"]) and ops1[6] == ["logic_play"]
	proof["full_null_origin_passthrough"] = ops1[3][1] == null and ops1[4][1] == null and r1.get("origin") == null and r1.get("attempts") == 1
	proof["full_reloader_identity"] = is_same(r0.get("reloader"), reloader) and is_same(r1.get("reloader"), reloader)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlPlayNewSectorFullProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
