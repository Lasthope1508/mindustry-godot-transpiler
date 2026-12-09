extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# RiverNoiseFilter.options() (N2643):
# RiverNoiseFilter.options() (RiverNoiseFilter.java:14-26):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("scale", () -> scl, f -> scl = f, 1f, 500f),
#             new SliderOption("threshold", () -> threshold, f -> threshold = f, -1f, 1f),
#             new SliderOption("threshold2", () -> threshold2, f -> threshold2 = f, -1f, 1f),
#             new SliderOption("octaves", () -> octaves, f -> octaves = f, 1f, 10f),
#             new SliderOption("falloff", () -> falloff, f -> falloff = f, 0f, 1f),
#             new BlockOption("target", () -> target, b -> target = b, anyOptional),
#             new BlockOption("block", () -> block, b -> block = b, wallsOptional),
#             new BlockOption("floor", () -> floor, b -> floor = b, floorsOptional),
#             new BlockOption("floor2", () -> floor2, b -> floor2 = b, floorsOptional)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current field values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); BlockOption filter predicates travel by name ("anyOptional" / "wallsOptional" / "floorsOptional").
# Descriptor order follows the Java declaration order.
	var options: Array = filter_state.source_river_noise_filter_options_state(40.0, 0.0, 0.1, 1.0, 0.5, "air", "sandWall", "water", "deepwater").get("options")
	proof['options_size'] = options.size() == 9
	proof['options_scale_range'] = options[0].get("min") == 1.0 and options[0].get("max") == 500.0
	proof['options_threshold_range'] = options[1].get("min") == -1.0 and options[1].get("max") == 1.0
	proof['options_threshold2_range'] = options[2].get("min") == -1.0 and options[2].get("max") == 1.0
	proof['options_target_filter'] = options[5].get("filter") == "anyOptional"
	proof['options_block_filter'] = options[6].get("filter") == "wallsOptional"
	proof['options_floor_filter'] = options[7].get("filter") == "floorsOptional"
	proof['options_floor2_filter'] = options[8].get("filter") == "floorsOptional"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RiverNoiseFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
