extends Node

const schematic_state := preload("res://src/game/SourceSchematicState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Schematics.hasPreview(Schematic) (N2639):
# Schematics.hasPreview(Schematic) (core/src/mindustry/game/Schematics.java):
#     public boolean hasPreview(Schematic schematic){
#         return previews.containsKey(schematic);
# Frame: The frame hands the precomputed containsKey result; GD echoes the bool.

	proof['schematics_has_preview_value'] = schematic_state.source_schematics_has_preview_state(true).get("has_preview") == true
	proof['schematics_has_preview_is_bool'] = typeof(schematic_state.source_schematics_has_preview_state(true).get("has_preview")) == TYPE_BOOL
	proof['schematics_has_preview_idempotent'] = schematic_state.source_schematics_has_preview_state(true) == schematic_state.source_schematics_has_preview_state(true)
	proof['schematics_has_preview_returns_bool'] = typeof(schematic_state.source_schematics_has_preview_state(true).get("has_preview")) == TYPE_BOOL
	proof['schematics_has_preview_result_has_key'] = schematic_state.source_schematics_has_preview_state(true).has("has_preview")
	proof['schematics_has_preview_result_size_one'] = schematic_state.source_schematics_has_preview_state(true).size() == 1
	proof['schematics_has_preview_true'] = schematic_state.source_schematics_has_preview_state(true).get("has_preview") == true
	proof['schematics_has_preview_false'] = schematic_state.source_schematics_has_preview_state(false).get("has_preview") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SchematicsHasPreviewProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
