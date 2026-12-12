extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Universe.getLastLoadout() (N2720)
	var current: Dictionary = {"name": "current"}
	var basic: Dictionary = {"name": "basic-shard"}
	var gen: Dictionary = {"name": "generator-default"}
	proof["set_value_returned"] = is_same(state.source_universe_get_last_loadout_state(current, true, true, basic, gen).get("last_loadout"), current)
	proof["set_value_ignores_sector"] = is_same(state.source_universe_get_last_loadout_state(current, false, false, basic, gen).get("last_loadout"), current)
	proof["no_sector_basic_shard"] = is_same(state.source_universe_get_last_loadout_state(null, false, true, basic, gen).get("last_loadout"), basic)
	proof["no_generator_basic_shard"] = is_same(state.source_universe_get_last_loadout_state(null, true, false, basic, gen).get("last_loadout"), basic)
	proof["sector_and_generator_default"] = is_same(state.source_universe_get_last_loadout_state(null, true, true, basic, gen).get("last_loadout"), gen)
	proof["identity_of_chosen"] = is_same(state.source_universe_get_last_loadout_state(null, false, false, basic, gen).get("last_loadout"), basic)
	var empty: Dictionary = {}
	proof["empty_dict_is_set_value"] = is_same(state.source_universe_get_last_loadout_state(empty, true, true, basic, gen).get("last_loadout"), empty)
	proof["fallback_not_mutated"] = basic.get("name") == "basic-shard" and basic.size() == 1 and gen.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseGetLastLoadoutProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
