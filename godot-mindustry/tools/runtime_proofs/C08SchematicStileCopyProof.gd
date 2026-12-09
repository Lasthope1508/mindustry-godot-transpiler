extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematic.Stile.copy() (N2640):
# Schematic.Stile.copy() (Schematic.java:154-156):
#         public Stile copy(){
#             return new Stile(block, x, y, config, rotation);
# Frame: The copy constructor fields are precomputed; GD returns them as a
# stile dictionary (the copy-constructor-to-dict frame).

	proof['stile_copy_value'] = schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1).get("stile").get("block") == "copper-wall" and schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1).get("stile").get("x") == 2 and schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1).get("stile").get("y") == 3 and schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1).get("stile").get("config") == "test-config" and schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1).get("stile").get("rotation") == 1
	proof['stile_copy_is_dict'] = typeof(schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1).get("stile")) == TYPE_DICTIONARY
	proof['stile_copy_idempotent'] = schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1) == schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1)
	proof['stile_copy_returns_dict'] = typeof(schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1).get("stile")) == TYPE_DICTIONARY
	proof['stile_copy_result_has_key'] = schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1).has("stile")
	proof['stile_copy_result_size_one'] = schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1).size() == 1
	proof['stile_copy_block'] = schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1).get("stile").get("block") == "copper-wall"
	proof['stile_copy_rotation'] = schematic_state.source_schematic_stile_copy_state("copper-wall", 2, 3, "test-config", 1).get("stile").get("rotation") == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicStileCopyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
