extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematics.getLoadouts() (N2639):
# Schematics.getLoadouts() (core/src/mindustry/game/Schematics.java):
#     public ObjectMap<CoreBlock, Seq<Schematic>> getLoadouts(){
#         return loadouts;
# Frame: The frame hands the precomputed map (core-block name to loadout list); GD echoes it.

	proof['schematics_get_loadouts_all_value'] = schematic_state.source_schematics_get_loadouts_all_state({"core-shard": ["schem-a"]}).get("loadouts") == {"core-shard": ["schem-a"]}
	proof['schematics_get_loadouts_all_is_dictionary'] = typeof(schematic_state.source_schematics_get_loadouts_all_state({"core-shard": ["schem-a"]}).get("loadouts")) == TYPE_DICTIONARY
	proof['schematics_get_loadouts_all_idempotent'] = schematic_state.source_schematics_get_loadouts_all_state({"core-shard": ["schem-a"]}) == schematic_state.source_schematics_get_loadouts_all_state({"core-shard": ["schem-a"]})
	proof['schematics_get_loadouts_all_returns_dictionary'] = typeof(schematic_state.source_schematics_get_loadouts_all_state({"core-shard": ["schem-a"]}).get("loadouts")) == TYPE_DICTIONARY
	proof['schematics_get_loadouts_all_result_has_key'] = schematic_state.source_schematics_get_loadouts_all_state({"core-shard": ["schem-a"]}).has("loadouts")
	proof['schematics_get_loadouts_all_result_size_one'] = schematic_state.source_schematics_get_loadouts_all_state({"core-shard": ["schem-a"]}).size() == 1
	proof['schematics_get_loadouts_all_length'] = schematic_state.source_schematics_get_loadouts_all_state({"core-shard": ["schem-a"]}).get("loadouts").size() == 1
	proof['schematics_get_loadouts_all_empty'] = schematic_state.source_schematics_get_loadouts_all_state({}).get("loadouts").is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsGetLoadoutsAllProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
