extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematic.description() (N2639):
# Schematic.description() (core/src/mindustry/game/Schematic.java):
#     public String description(){
#         return tags.get("description", "");
# Frame: The frame hands the precomputed tags dictionary; GD Dictionary.get supplies the default.

	proof['schematic_description_value'] = schematic_state.source_schematic_description_state({"description": "A test schematic"}).get("description") == "A test schematic"
	proof['schematic_description_is_string'] = typeof(schematic_state.source_schematic_description_state({"description": "A test schematic"}).get("description")) == TYPE_STRING
	proof['schematic_description_idempotent'] = schematic_state.source_schematic_description_state({"description": "A test schematic"}) == schematic_state.source_schematic_description_state({"description": "A test schematic"})
	proof['schematic_description_returns_string'] = typeof(schematic_state.source_schematic_description_state({"description": "A test schematic"}).get("description")) == TYPE_STRING
	proof['schematic_description_result_has_key'] = schematic_state.source_schematic_description_state({"description": "A test schematic"}).has("description")
	proof['schematic_description_result_size_one'] = schematic_state.source_schematic_description_state({"description": "A test schematic"}).size() == 1
	proof['schematic_description_length'] = schematic_state.source_schematic_description_state({"description": "A test schematic"}).get("description").length() == 16
	proof['schematic_description_default'] = schematic_state.source_schematic_description_state({}).get("description") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicDescriptionProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
