extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematics.getDefaultLoadout(CoreBlock) (N2639):
# Schematics.getDefaultLoadout(CoreBlock) (core/src/mindustry/game/Schematics.java):
#     public @Nullable Schematic getDefaultLoadout(CoreBlock block){
#         return defaultLoadouts.get(block);
# Frame: The frame hands the precomputed default loadout (or null); GD echoes the Variant.

	proof['schematics_get_default_loadout_value'] = schematic_state.source_schematics_get_default_loadout_state("schem-a").get("default_loadout") == "schem-a"
	proof['schematics_get_default_loadout_present'] = typeof(schematic_state.source_schematics_get_default_loadout_state("schem-a").get("default_loadout")) == TYPE_STRING
	proof['schematics_get_default_loadout_null'] = schematic_state.source_schematics_get_default_loadout_state(null).get("default_loadout") == null
	proof['schematics_get_default_loadout_idempotent'] = schematic_state.source_schematics_get_default_loadout_state("schem-a") == schematic_state.source_schematics_get_default_loadout_state("schem-a")
	proof['schematics_get_default_loadout_result_has_key'] = schematic_state.source_schematics_get_default_loadout_state("schem-a").has("default_loadout")
	proof['schematics_get_default_loadout_result_size_one'] = schematic_state.source_schematics_get_default_loadout_state("schem-a").size() == 1
	proof['schematics_get_default_loadout_passthrough'] = schematic_state.source_schematics_get_default_loadout_state("other-schem").get("default_loadout") == "other-schem"
	proof['schematics_get_default_loadout_typeof_nil'] = typeof(schematic_state.source_schematics_get_default_loadout_state(null).get("default_loadout")) == TYPE_NIL

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsGetDefaultLoadoutProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
