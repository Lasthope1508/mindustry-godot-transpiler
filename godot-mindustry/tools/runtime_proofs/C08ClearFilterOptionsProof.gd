extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# ClearFilter.options() (N2642):
# ClearFilter.options() (ClearFilter.java:15-20):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new BlockOption("target", () -> target, b -> target = b, anyOptional),
#             new BlockOption("replacement", () -> replace, b -> replace = b, anyOptional),
#             new BlockOption("ignore", () -> ignore, b -> ignore = b, anyOptional)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current target/replacement/ignore block names precomputed; BlockOption filter predicates travel by name ("anyOptional").
# Descriptor order follows the Java declaration order.

	var options: Array = filter_state.source_clear_filter_options_state("stone", "air", "air").get("options")
	proof['options_size'] = options.size() == 3
	proof['options_target_name'] = options[0].get("name") == "target"
	proof['options_replacement_name'] = options[1].get("name") == "replacement"
	proof['options_ignore_name'] = options[2].get("name") == "ignore"
	proof['options_target_value'] = options[0].get("value") == "stone"
	proof['options_all_blocks'] = options.all(func(d): return d.get("kind") == "block")
	proof['options_filter_any_optional'] = options.all(func(d): return d.get("filter") == "anyOptional")
	proof['options_first_kind'] = options[0].get("kind") == "block"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ClearFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
