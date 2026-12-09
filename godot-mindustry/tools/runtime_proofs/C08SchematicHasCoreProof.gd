extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematic.hasCore() (N2646):
# Schematic.hasCore() (core/src/mindustry/game/Schematic.java):
#     public boolean hasCore(){
#         return tiles.contains(s -> s.block instanceof CoreBlock);
# Frame: The frame hands the precomputed per-tile is-CoreBlock flags; GD checks whether any tile is a core.

	proof['schematic_has_core_value'] = schematic_state.source_schematic_has_core_state([false, true, false]).get("has_core") == true
	proof['schematic_has_core_absent'] = schematic_state.source_schematic_has_core_state([false, false]).get("has_core") == false
	proof['schematic_has_core_empty'] = schematic_state.source_schematic_has_core_state([]).get("has_core") == false
	proof['schematic_has_core_single_true'] = schematic_state.source_schematic_has_core_state([true]).get("has_core") == true
	proof['schematic_has_core_returns_bool'] = typeof(schematic_state.source_schematic_has_core_state([true]).get("has_core")) == TYPE_BOOL
	proof['schematic_has_core_result_has_key'] = schematic_state.source_schematic_has_core_state([true]).has("has_core")
	proof['schematic_has_core_result_size_one'] = schematic_state.source_schematic_has_core_state([true]).size() == 1
	proof['schematic_has_core_idempotent'] = schematic_state.source_schematic_has_core_state([false, true]) == schematic_state.source_schematic_has_core_state([false, true])

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicHasCoreProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
