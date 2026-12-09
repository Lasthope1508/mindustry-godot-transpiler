extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# DistortFilter.options() (N2642):
# DistortFilter.options() (DistortFilter.java:11-16):
#     public FilterOption[] options(){
#         return new SliderOption[]{
#             new SliderOption("scale", () -> scl, f -> scl = f, 1f, 200f),
#             new SliderOption("mag", () -> mag, f -> mag = f, 0.5f, 100f)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current scl/mag values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); the return literal is SliderOption[] but the declared return type is FilterOption[].
# Descriptor order follows the Java declaration order.

	var options: Array = filter_state.source_distort_filter_options_state(40.0, 5.0).get("options")
	proof['options_size'] = options.size() == 2
	proof['options_scale_name'] = options[0].get("name") == "scale"
	proof['options_scale_range'] = options[0].get("min") == 1.0 and options[0].get("max") == 200.0
	proof['options_mag_range'] = options[1].get("min") == 0.5 and options[1].get("max") == 100.0
	proof['options_scale_value'] = options[0].get("value") == 40.0
	proof['options_mag_value'] = options[1].get("value") == 5.0
	proof['options_scale_step'] = options[0].get("step") == (200.0 - 1.0) / 200.0
	proof['options_both_sliders'] = options.all(func(d): return d.get("kind") == "slider")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08DistortFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
