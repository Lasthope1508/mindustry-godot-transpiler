extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# BlendFilter.options() (N2642):
# BlendFilter.options() (BlendFilter.java:14-21):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("radius", () -> radius, f -> radius = f, 1f, 10f),
#             new BlockOption("block", () -> block, b -> block = b, anyOptional),
#             new BlockOption("floor", () -> floor, b -> floor = b, anyOptional),
#             new BlockOption("ignore", () -> ignore, b -> ignore = b, anyOptional)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current radius/block/floor/ignore values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); a BlockOption filter predicate travels by name ("anyOptional").
# Descriptor order follows the Java declaration order.

	var options: Array = filter_state.source_blend_filter_options_state(2.0, "sand", "sandWater", "air").get("options")
	proof['options_size'] = options.size() == 4
	proof['options_radius_name'] = options[0].get("name") == "radius"
	proof['options_radius_range'] = options[0].get("min") == 1.0 and options[0].get("max") == 10.0
	proof['options_radius_value'] = options[0].get("value") == 2.0
	proof['options_radius_step'] = options[0].get("step") == (10.0 - 1.0) / 200.0
	proof['options_block_filter'] = options[1].get("filter") == "anyOptional"
	proof['options_block_value'] = options[1].get("value") == "sand"
	proof['options_ignore_name'] = options[3].get("name") == "ignore"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BlendFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
