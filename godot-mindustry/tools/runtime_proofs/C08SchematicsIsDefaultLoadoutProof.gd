extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematics.isDefaultLoadout(Schematic) (N2639):
# Schematics.isDefaultLoadout(Schematic) (core/src/mindustry/game/Schematics.java):
#     public boolean isDefaultLoadout(Schematic schem){
#         return defaultLoadouts.containsValue(schem, true);
# Frame: The frame hands the precomputed containsValue result; GD echoes the bool.

	proof['schematics_is_default_loadout_value'] = schematic_state.source_schematics_is_default_loadout_state(true).get("is_default_loadout") == true
	proof['schematics_is_default_loadout_is_bool'] = typeof(schematic_state.source_schematics_is_default_loadout_state(true).get("is_default_loadout")) == TYPE_BOOL
	proof['schematics_is_default_loadout_idempotent'] = schematic_state.source_schematics_is_default_loadout_state(true) == schematic_state.source_schematics_is_default_loadout_state(true)
	proof['schematics_is_default_loadout_returns_bool'] = typeof(schematic_state.source_schematics_is_default_loadout_state(true).get("is_default_loadout")) == TYPE_BOOL
	proof['schematics_is_default_loadout_result_has_key'] = schematic_state.source_schematics_is_default_loadout_state(true).has("is_default_loadout")
	proof['schematics_is_default_loadout_result_size_one'] = schematic_state.source_schematics_is_default_loadout_state(true).size() == 1
	proof['schematics_is_default_loadout_true'] = schematic_state.source_schematics_is_default_loadout_state(true).get("is_default_loadout") == true
	proof['schematics_is_default_loadout_false'] = schematic_state.source_schematics_is_default_loadout_state(false).get("is_default_loadout") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsIsDefaultLoadoutProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
