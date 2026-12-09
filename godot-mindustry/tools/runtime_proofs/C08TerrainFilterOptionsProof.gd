extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# TerrainFilter.options() (N2643):
# TerrainFilter.options() (TerrainFilter.java:15-27):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("scale", () -> scl, f -> scl = f, 1f, 500f),
#             new SliderOption("mag", () -> magnitude, f -> magnitude = f, 0f, 2f),
#             new SliderOption("threshold", () -> threshold, f -> threshold = f, 0f, 1f),
#             new SliderOption("circle-scale", () -> circleScl, f -> circleScl = f, 0f, 3f),
#             new SliderOption("octaves", () -> octaves, f -> octaves = f, 1f, 10f),
#             new SliderOption("falloff", () -> falloff, f -> falloff = f, 0f, 1f),
#             new SliderOption("tilt", () -> tilt, f -> tilt = f, -4f, 4f),
#             new BlockOption("floor", () -> floor, b -> floor = b, floorsOptional),
#             new BlockOption("wall", () -> block, b -> block = b, wallsOnly)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current field values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); BlockOption filter predicates travel by name ("floorsOptional" / "wallsOnly"). The "mag" slider reads the magnitude field and "circle-scale" reads circleScl.
# Descriptor order follows the Java declaration order.
	var options: Array = filter_state.source_terrain_filter_options_state(40.0, 1.0, 0.9, 2.1, 3.0, 0.5, 0.0, "air", "stoneWall").get("options")
	proof['options_size'] = options.size() == 9
	proof['options_scale_range'] = options[0].get("min") == 1.0 and options[0].get("max") == 500.0
	proof['options_mag_range'] = options[1].get("min") == 0.0 and options[1].get("max") == 2.0
	proof['options_threshold_range'] = options[2].get("min") == 0.0 and options[2].get("max") == 1.0
	proof['options_circle_scale_range'] = options[3].get("min") == 0.0 and options[3].get("max") == 3.0
	proof['options_floor_filter'] = options[7].get("filter") == "floorsOptional"
	proof['options_wall_filter'] = options[8].get("filter") == "wallsOnly"
	proof['options_tilt_range'] = options[6].get("min") == -4.0 and options[6].get("max") == 4.0

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TerrainFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
