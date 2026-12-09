extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematics.getMaxLaunchSize(Block) (N2639):
# Schematics.getMaxLaunchSize(Block) (core/src/mindustry/game/Schematics.java):
#     public int getMaxLaunchSize(Block block){
#         return block.size + maxLoadoutSchematicPad*2;
# Frame: The frame hands the precomputed block size and pad; GD evaluates the one-line arithmetic verbatim.

	proof['schematics_get_max_launch_size_value'] = schematic_state.source_schematics_get_max_launch_size_state(3, 2).get("max_launch_size") == 7
	proof['schematics_get_max_launch_size_is_int'] = typeof(schematic_state.source_schematics_get_max_launch_size_state(3, 2).get("max_launch_size")) == TYPE_INT
	proof['schematics_get_max_launch_size_idempotent'] = schematic_state.source_schematics_get_max_launch_size_state(3, 2) == schematic_state.source_schematics_get_max_launch_size_state(3, 2)
	proof['schematics_get_max_launch_size_returns_int'] = typeof(schematic_state.source_schematics_get_max_launch_size_state(3, 2).get("max_launch_size")) == TYPE_INT
	proof['schematics_get_max_launch_size_result_has_key'] = schematic_state.source_schematics_get_max_launch_size_state(3, 2).has("max_launch_size")
	proof['schematics_get_max_launch_size_result_size_one'] = schematic_state.source_schematics_get_max_launch_size_state(3, 2).size() == 1
	proof['schematics_get_max_launch_size_pad_zero'] = schematic_state.source_schematics_get_max_launch_size_state(3, 0).get("max_launch_size") == 3
	proof['schematics_get_max_launch_size_formula'] = schematic_state.source_schematics_get_max_launch_size_state(5, 1).get("max_launch_size") == 7

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsGetMaxLaunchSizeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
