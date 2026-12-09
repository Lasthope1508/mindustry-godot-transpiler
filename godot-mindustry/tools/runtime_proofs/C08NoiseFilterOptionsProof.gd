extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# NoiseFilter.options() (N2642):
# NoiseFilter.options() (NoiseFilter.java:14-23):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("scale", () -> scl, f -> scl = f, 1f, 500f),
#             new SliderOption("threshold", () -> threshold, f -> threshold = f, 0f, 1f),
#             new SliderOption("octaves", () -> octaves, f -> octaves = f, 1f, 10f),
#             new SliderOption("falloff", () -> falloff, f -> falloff = f, 0f, 1f),
#             new SliderOption("tilt", () -> tilt, f -> tilt = f, -4f, 4f),
#             new BlockOption("target", () -> target, b -> target = b, anyOptional),
#             new BlockOption("floor", () -> floor, b -> floor = b, floorsOptional),
#             new BlockOption("wall", () -> block, b -> block = b, wallsOptional)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current field values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); BlockOption filter predicates travel by name ("anyOptional" / "floorsOptional" / "wallsOptional").
# Descriptor order follows the Java declaration order.

	var options: Array = filter_state.source_noise_filter_options_state(40.0, 0.5, 3.0, 0.5, 0.0, "air", "stone", "stoneWall").get("options")
	proof['options_size'] = options.size() == 8
	proof['options_scale_range'] = options[0].get("min") == 1.0 and options[0].get("max") == 500.0
	proof['options_tilt_range'] = options[4].get("min") == -4.0 and options[4].get("max") == 4.0
	proof['options_target_filter'] = options[5].get("filter") == "anyOptional"
	proof['options_floor_filter'] = options[6].get("filter") == "floorsOptional"
	proof['options_wall_filter'] = options[7].get("filter") == "wallsOptional"
	proof['options_octaves_value'] = options[2].get("value") == 3.0
	proof['options_first_name'] = options[0].get("name") == "scale"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NoiseFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
