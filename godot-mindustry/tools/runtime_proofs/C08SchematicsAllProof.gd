extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematics.all() (N2639):
# Schematics.all() (core/src/mindustry/game/Schematics.java):
#     public Seq<Schematic> all(){
#         return all;
# Frame: The frame hands the precomputed schematic list; GD echoes it.

	proof['schematics_all_value'] = schematic_state.source_schematics_all_state(["schem-a", "schem-b"]).get("all") == ["schem-a", "schem-b"]
	proof['schematics_all_is_array'] = typeof(schematic_state.source_schematics_all_state(["schem-a", "schem-b"]).get("all")) == TYPE_ARRAY
	proof['schematics_all_idempotent'] = schematic_state.source_schematics_all_state(["schem-a", "schem-b"]) == schematic_state.source_schematics_all_state(["schem-a", "schem-b"])
	proof['schematics_all_returns_array'] = typeof(schematic_state.source_schematics_all_state(["schem-a", "schem-b"]).get("all")) == TYPE_ARRAY
	proof['schematics_all_result_has_key'] = schematic_state.source_schematics_all_state(["schem-a", "schem-b"]).has("all")
	proof['schematics_all_result_size_one'] = schematic_state.source_schematics_all_state(["schem-a", "schem-b"]).size() == 1
	proof['schematics_all_length'] = schematic_state.source_schematics_all_state(["schem-a", "schem-b"]).get("all").size() == 2
	proof['schematics_all_empty'] = schematic_state.source_schematics_all_state([]).get("all").is_empty()

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsAllProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
