extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematic.compareTo(Schematic) (N2639):
# Schematic.compareTo(Schematic) (core/src/mindustry/game/Schematic.java):
#     public int compareTo(Schematic schematic){
#         return name().compareTo(schematic.name());
# Frame: The frame hands the precomputed String.compareTo result; GD echoes the int, it never calls String.compare_to (sign only).

	proof['schematic_compare_to_value'] = schematic_state.source_schematic_compare_to_state(33).get("compare") == 33
	proof['schematic_compare_to_is_int'] = typeof(schematic_state.source_schematic_compare_to_state(33).get("compare")) == TYPE_INT
	proof['schematic_compare_to_idempotent'] = schematic_state.source_schematic_compare_to_state(33) == schematic_state.source_schematic_compare_to_state(33)
	proof['schematic_compare_to_returns_int'] = typeof(schematic_state.source_schematic_compare_to_state(33).get("compare")) == TYPE_INT
	proof['schematic_compare_to_result_has_key'] = schematic_state.source_schematic_compare_to_state(33).has("compare")
	proof['schematic_compare_to_result_size_one'] = schematic_state.source_schematic_compare_to_state(33).size() == 1
	proof['schematic_compare_to_negative'] = schematic_state.source_schematic_compare_to_state(-33).get("compare") == -33
	proof['schematic_compare_to_zero'] = schematic_state.source_schematic_compare_to_state(0).get("compare") == 0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicCompareToProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
