extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# ScatterFilter.options() (N2643):
# ScatterFilter.options() (ScatterFilter.java:14-21):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("chance", () -> chance, f -> chance = f, 0f, 1f),
#             new BlockOption("flooronto", () -> flooronto, b -> flooronto = b, floorsOptional),
#             new BlockOption("floor", () -> floor, b -> floor = b, floorsOptional),
#             new BlockOption("block", () -> block, b -> block = b, wallsOresOptional)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current field values precomputed; a SliderOption step defaults to (max - min) / 200 and display defaults to true (FilterOption.java); BlockOption filter predicates travel by name ("floorsOptional" / "wallsOresOptional").
# Descriptor order follows the Java declaration order.
	var options: Array = filter_state.source_scatter_filter_options_state(0.013, "air", "air", "air").get("options")
	proof['options_size'] = options.size() == 4
	proof['options_chance_range'] = options[0].get("min") == 0.0 and options[0].get("max") == 1.0
	proof['options_chance_value'] = options[0].get("value") == 0.013
	proof['options_flooronto_filter'] = options[1].get("filter") == "floorsOptional"
	proof['options_floor_filter'] = options[2].get("filter") == "floorsOptional"
	proof['options_block_filter'] = options[3].get("filter") == "wallsOresOptional"
	proof['options_first_name'] = options[0].get("name") == "chance"
	proof['options_last_name'] = options[3].get("name") == "block"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScatterFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
