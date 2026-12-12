extends Node

const state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _schem(width: int, height: int, tiles: Array) -> Dictionary:
	return {"name": "s", "width": width, "height": height, "tiles": tiles}


func _core(block: String, size: int) -> Dictionary:
	return {"block": block, "is_core": true, "sandbox_only": false, "unlocked": true, "size": size}


func _tile(block: String, sandbox_only: bool, unlocked: bool) -> Dictionary:
	return {"block": block, "is_core": false, "sandbox_only": sandbox_only, "unlocked": unlocked, "size": 1}


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Schematics.checkLoadout(Schematic, boolean) (N2720)
	# pad 2, core size 3 -> maxSize 7 via getMaxLaunchSize.
	var valid := _schem(5, 5, [_core("core-shard", 3), _tile("conveyor", false, true)])
	var no_core := state.source_schematics_check_loadout_state({}, {}, _schem(5, 5, [_tile("conveyor", false, true)]), false, 2)
	proof["no_core_unchanged"] = no_core.get("loadouts").is_empty() and no_core.get("default_loadouts").is_empty()
	var oversize := state.source_schematics_check_loadout_state({}, {}, _schem(8, 5, [_core("core-shard", 3)]), true, 2)
	var overheight := state.source_schematics_check_loadout_state({}, {}, _schem(5, 8, [_core("core-shard", 3)]), true, 2)
	proof["custom_oversize_rejected"] = oversize.get("loadouts").is_empty() and overheight.get("loadouts").is_empty()
	var sandbox := state.source_schematics_check_loadout_state({}, {}, _schem(5, 5, [_core("core-shard", 3), _tile("sandbox-block", true, true)]), true, 2)
	proof["custom_sandbox_rejected"] = sandbox.get("loadouts").is_empty()
	var locked := state.source_schematics_check_loadout_state({}, {}, _schem(5, 5, [_core("core-shard", 3), _tile("locked-block", false, false)]), true, 2)
	proof["custom_locked_rejected"] = locked.get("loadouts").is_empty()
	var multi := state.source_schematics_check_loadout_state({}, {}, _schem(5, 5, [_core("core-shard", 3), _core("core-foundation", 4)]), true, 2)
	proof["custom_multi_core_rejected"] = multi.get("loadouts").is_empty()
	var edge := _schem(7, 7, [_core("core-shard", 3)])
	var custom_ok := state.source_schematics_check_loadout_state({}, {}, edge, true, 2)
	proof["custom_valid_cached_not_default"] = custom_ok.get("loadouts").get("core-shard", []).size() == 1 and custom_ok.get("default_loadouts").is_empty()
	var first := state.source_schematics_check_loadout_state({}, {}, valid, false, 2)
	var second_schem := _schem(4, 4, [_core("core-shard", 3)])
	var second := state.source_schematics_check_loadout_state(first.get("loadouts"), first.get("default_loadouts"), second_schem, false, 2)
	proof["non_custom_becomes_default"] = is_same(first.get("default_loadouts").get("core-shard"), valid) and is_same(second.get("default_loadouts").get("core-shard"), second_schem) and second.get("loadouts").get("core-shard", []).size() == 2
	var in_loadouts: Dictionary = {"core-shard": [valid]}
	var in_defaults: Dictionary = {}
	state.source_schematics_check_loadout_state(in_loadouts, in_defaults, second_schem, false, 2)
	proof["input_not_mutated"] = in_loadouts.get("core-shard", []).size() == 1 and in_defaults.is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsCheckLoadoutProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
