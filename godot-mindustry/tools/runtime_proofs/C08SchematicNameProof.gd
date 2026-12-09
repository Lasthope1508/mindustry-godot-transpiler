extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematic.name() (N2639):
# Schematic.name() (core/src/mindustry/game/Schematic.java):
#     public String name(){
#         return tags.get("name", "unknown");
# Frame: The frame hands the precomputed tags dictionary; GD Dictionary.get supplies the default.

	proof['schematic_name_value'] = schematic_state.source_schematic_name_state({"name": "my-schem"}).get("name") == "my-schem"
	proof['schematic_name_is_string'] = typeof(schematic_state.source_schematic_name_state({"name": "my-schem"}).get("name")) == TYPE_STRING
	proof['schematic_name_idempotent'] = schematic_state.source_schematic_name_state({"name": "my-schem"}) == schematic_state.source_schematic_name_state({"name": "my-schem"})
	proof['schematic_name_returns_string'] = typeof(schematic_state.source_schematic_name_state({"name": "my-schem"}).get("name")) == TYPE_STRING
	proof['schematic_name_result_has_key'] = schematic_state.source_schematic_name_state({"name": "my-schem"}).has("name")
	proof['schematic_name_result_size_one'] = schematic_state.source_schematic_name_state({"name": "my-schem"}).size() == 1
	proof['schematic_name_length'] = schematic_state.source_schematic_name_state({"name": "my-schem"}).get("name").length() == 8
	proof['schematic_name_default'] = schematic_state.source_schematic_name_state({}).get("name") == "unknown"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
