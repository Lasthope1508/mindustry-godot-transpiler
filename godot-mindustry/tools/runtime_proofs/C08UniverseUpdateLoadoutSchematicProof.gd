extends Node

const state := preload("res://src/game/SourceUniverseState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var schem := {"file_name_without_extension": "my-loadout"}
	var r: Dictionary = state.source_universe_update_loadout_schematic_state("core-shard", schem)
	proof["universe_update_loadout_schematic_ops"] = r.get("ops") == [["settings_put", "lastloadout-core-shard", "my-loadout"]]
	proof["universe_update_loadout_schematic_key"] = r.get("key") == "lastloadout-core-shard"
	proof["universe_update_loadout_schematic_value"] = r.get("value") == "my-loadout"
	proof["universe_update_loadout_schematic_null_file"] = state.source_universe_update_loadout_schematic_state("core-shard", {"file_name_without_extension": null}).get("value") == ""
	proof["universe_update_loadout_schematic_identity"] = is_same(r.get("last_loadout"), schem)
	proof["universe_update_loadout_schematic_keys"] = r.keys() == ["ops", "key", "value", "last_loadout"]
	proof["universe_update_loadout_schematic_repeatable"] = state.source_universe_update_loadout_schematic_state("core-shard", schem).get("ops") == r.get("ops")
	proof["universe_update_loadout_schematic_not_empty"] = not r.get("ops", []).is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UniverseUpdateLoadoutSchematicProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
