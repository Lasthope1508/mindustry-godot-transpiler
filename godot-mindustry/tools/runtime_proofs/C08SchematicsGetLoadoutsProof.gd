extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematics.getLoadouts(CoreBlock) (N2639):
# Schematics.getLoadouts(CoreBlock) (core/src/mindustry/game/Schematics.java):
#     public Seq<Schematic> getLoadouts(CoreBlock block){
#         return loadouts.get(block, Seq::new);
# Frame: The frame hands the precomputed loadout list (empty when the block has none); GD echoes it.

	proof['schematics_get_loadouts_value'] = schematic_state.source_schematics_get_loadouts_state(["schem-a"]).get("loadouts") == ["schem-a"]
	proof['schematics_get_loadouts_is_array'] = typeof(schematic_state.source_schematics_get_loadouts_state(["schem-a"]).get("loadouts")) == TYPE_ARRAY
	proof['schematics_get_loadouts_idempotent'] = schematic_state.source_schematics_get_loadouts_state(["schem-a"]) == schematic_state.source_schematics_get_loadouts_state(["schem-a"])
	proof['schematics_get_loadouts_returns_array'] = typeof(schematic_state.source_schematics_get_loadouts_state(["schem-a"]).get("loadouts")) == TYPE_ARRAY
	proof['schematics_get_loadouts_result_has_key'] = schematic_state.source_schematics_get_loadouts_state(["schem-a"]).has("loadouts")
	proof['schematics_get_loadouts_result_size_one'] = schematic_state.source_schematics_get_loadouts_state(["schem-a"]).size() == 1
	proof['schematics_get_loadouts_length'] = schematic_state.source_schematics_get_loadouts_state(["schem-a"]).get("loadouts").size() == 1
	proof['schematics_get_loadouts_empty'] = schematic_state.source_schematics_get_loadouts_state([]).get("loadouts").is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsGetLoadoutsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
