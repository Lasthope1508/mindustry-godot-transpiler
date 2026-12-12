extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Universe.updateLoadout(CoreBlock) (N2720): delegate descriptor only;
	# the two-arg callee settings-write is not ported.
	var r := state.source_universe_update_loadout_state("core-shard", 3)
	var schem: Dictionary = r.get("schematic")
	var tiles: Array = schem.get("tiles")
	proof["delegate_block_named"] = r.get("block") == "core-shard"
	proof["single_tile"] = tiles.size() == 1 and tiles[0].get("block") == "core-shard"
	proof["tile_at_origin"] = tiles[0].get("x") == 0 and tiles[0].get("y") == 0
	proof["tile_config_null_rotation_0"] = tiles[0].get("config") == null and tiles[0].get("rotation") == 0
	proof["tags_empty"] = schem.get("tags").is_empty()
	proof["width_height_equal_size"] = schem.get("width") == 3 and schem.get("height") == 3
	var r1 := state.source_universe_update_loadout_state("core-mini", 1)
	proof["size_1_core"] = r1.get("schematic").get("width") == 1 and r1.get("schematic").get("height") == 1
	var r4 := state.source_universe_update_loadout_state("core-foundation", 4)
	proof["size_4_core"] = r4.get("block") == "core-foundation" and r4.get("schematic").get("width") == 4 and r4.get("schematic").get("tiles")[0].get("block") == "core-foundation"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseUpdateLoadoutProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
