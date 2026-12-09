extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# GenerateFilter.GenerateInput.tile(float, float) (N2645):
# GenerateFilter.GenerateInput.tile(float, float) (GenerateFilter.java:175-176):
#         Tile tile(float x, float y){
#             return buffer.get(Mathf.clamp((int)x, 0, width - 1), Mathf.clamp((int)y, 0, height - 1));
#         }
# Frame: buffer is the generation buffer (local generator data, NOT the live
# world); tiles arrive as ids in a flat row-major Array, so GD indexes
# buffer[y * width + x]. (int)x is a Java truncate-toward-zero cast and GD
# int() truncates the same way; negative coords clamp to 0 AFTER the cast.

	var buffer: Array = [10, 11, 12, 20, 21, 22]
	proof['tile_value'] = filter_state.source_generate_input_tile_state(buffer, 3, 2, 1.5, 0.5).get("tile") == 11
	proof['tile_is_int'] = typeof(filter_state.source_generate_input_tile_state(buffer, 3, 2, 1.5, 0.5).get("tile")) == TYPE_INT
	proof['tile_idempotent'] = filter_state.source_generate_input_tile_state(buffer, 3, 2, 1.5, 0.5) == filter_state.source_generate_input_tile_state(buffer, 3, 2, 1.5, 0.5)
	proof['tile_returns_int'] = typeof(filter_state.source_generate_input_tile_state(buffer, 3, 2, 1.5, 0.5).get("tile")) == TYPE_INT
	proof['tile_result_has_key'] = filter_state.source_generate_input_tile_state(buffer, 3, 2, 1.5, 0.5).has("tile")
	proof['tile_result_size_one'] = filter_state.source_generate_input_tile_state(buffer, 3, 2, 1.5, 0.5).size() == 1
	proof['tile_clamps_negative'] = filter_state.source_generate_input_tile_state(buffer, 3, 2, -2.7, -1.0).get("tile") == 10
	proof['tile_clamps_overflow'] = filter_state.source_generate_input_tile_state(buffer, 3, 2, 99.9, 99.9).get("tile") == 22

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08GenerateInputTileProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
