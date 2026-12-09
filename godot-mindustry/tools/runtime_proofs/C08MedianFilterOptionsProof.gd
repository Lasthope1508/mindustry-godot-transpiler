extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# MedianFilter.options() (N2642):
# MedianFilter.options() (MedianFilter.java:18-23):
#     public FilterOption[] options(){
#         return new SliderOption[]{
#             new SliderOption("radius", () -> radius, f -> radius = f, 1f, 10f),
#             new SliderOption("percentile", () -> percentile, f -> percentile = f, 0f, 1f)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current radius/percentile values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); the return literal is SliderOption[] but the declared return type is FilterOption[].
# Descriptor order follows the Java declaration order.

	var options: Array = filter_state.source_median_filter_options_state(2.0, 0.5).get("options")
	proof['options_size'] = options.size() == 2
	proof['options_radius_range'] = options[0].get("min") == 1.0 and options[0].get("max") == 10.0
	proof['options_percentile_range'] = options[1].get("min") == 0.0 and options[1].get("max") == 1.0
	proof['options_radius_value'] = options[0].get("value") == 2.0
	proof['options_percentile_value'] = options[1].get("value") == 0.5
	proof['options_percentile_step'] = options[1].get("step") == (1.0 - 0.0) / 200.0
	proof['options_both_sliders'] = options.all(func(d): return d.get("kind") == "slider")
	proof['options_first_name'] = options[0].get("name") == "radius"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MedianFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
