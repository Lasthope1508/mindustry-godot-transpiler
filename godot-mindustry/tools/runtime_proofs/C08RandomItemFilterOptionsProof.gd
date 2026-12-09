extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# RandomItemFilter.options() (N2643):
# RandomItemFilter.options() (RandomItemFilter.java:14-16):
#     public FilterOption[] options(){
#         return new FilterOption[0];
#     }
# The method returns an empty FilterOption array -- the proof pins the empty Array; no field is read, so the function takes no inputs.
# Descriptor order follows the Java declaration order.
	var result: Dictionary = filter_state.source_random_item_filter_options_state()
	var options: Array = result.get("options")
	proof['options_size'] = options.size() == 0
	proof['options_empty'] = options.is_empty()
	proof['options_is_array'] = typeof(options) == TYPE_ARRAY
	proof['options_no_sliders'] = options.filter(func(d): return d.get("kind") == "slider").is_empty()
	proof['options_no_blocks'] = options.filter(func(d): return d.get("kind") == "block").is_empty()
	proof['options_no_toggles'] = options.filter(func(d): return d.get("kind") == "toggle").is_empty()
	proof['options_result_has_key'] = result.has("options")
	proof['options_result_single_key'] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RandomItemFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
