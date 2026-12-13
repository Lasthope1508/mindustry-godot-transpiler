extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SpawnPathFilter.apply(Tiles, GenerateInput) (N2748, maps/filters/SpawnPathFilter.java)
	var tiles: Array = [
		{"x": 1, "y": 1, "overlay": "spawn", "is_core": false, "team_is_wave": false},
		{"x": 8, "y": 8, "overlay": "air", "is_core": true, "team_is_wave": false},
		{"x": 2, "y": 2, "overlay": "air", "is_core": true, "team_is_wave": true},
		{"x": 3, "y": 3, "overlay": "spawn", "is_core": false, "team_is_wave": false},
	]
	var grid: Dictionary = {}
	for gx in 10:
		for gy in 10:
			grid["%d,%d" % [gx, gy]] = {"synthetic": false}
	var paths: Array = [[[{"x": 5, "y": 5}], [{"x": 5, "y": 5}]]]
	var r: Dictionary = state.source_spawn_path_filter_apply_state(tiles, paths, grid, 2, "stone-wall", 10, 10)
	proof["spawn_collects_cores_spawns"] = r.get("cores") == [[8, 8]] and r.get("spawns") == [[1, 1], [3, 3]]
	proof["spawn_wave_team_core_excluded"] = r.get("cores").size() == 1
	var ops: Array = r.get("ops")
	proof["spawn_radius_circle_strict"] = ops.size() == 18 and not ops.has([7, 5, "stone-wall"]) and not ops.has([3, 5, "stone-wall"]) and ops.has([6, 6, "stone-wall"])
	var edge_paths: Array = [[[{"x": 0, "y": 0}], []]]
	var edge: Dictionary = state.source_spawn_path_filter_apply_state(tiles, edge_paths, grid, 2, "stone-wall", 10, 10)
	var edge_ops: Array = edge.get("ops")
	var in_bounds: bool = true
	for op in edge_ops:
		if op[0] < 0 or op[1] < 0 or op[0] >= 10 or op[1] >= 10:
			in_bounds = false
	proof["spawn_bounds_clipped"] = in_bounds and edge_ops.size() == 4
	grid["5,5"] = {"synthetic": true}
	var synth: Dictionary = state.source_spawn_path_filter_apply_state(tiles, paths, grid, 2, "stone-wall", 10, 10)
	proof["spawn_synthetic_skipped"] = synth.get("ops").size() == 16 and not synth.get("ops").has([5, 5, "stone-wall"])
	proof["spawn_ops_order_duplicates"] = ops[0] == [4, 4, "stone-wall"] and ops[9] == [4, 4, "stone-wall"]
	var no_core: Dictionary = state.source_spawn_path_filter_apply_state([tiles[0]], [], grid, 2, "stone-wall", 10, 10)
	proof["spawn_no_cores_no_ops"] = no_core.get("cores").is_empty() and no_core.get("ops").is_empty() and no_core.get("spawns") == [[1, 1]]
	proof["spawn_result_keys"] = r.keys() == ["cores", "spawns", "ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SpawnPathFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
