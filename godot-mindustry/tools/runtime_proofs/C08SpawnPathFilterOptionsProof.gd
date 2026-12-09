extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# SpawnPathFilter.options() (N2643):
# SpawnPathFilter.options() (SpawnPathFilter.java:22-27):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("radius", () -> radius, f -> radius = (int)f, 1, 20).display(),
#             new BlockOption("wall", () -> block, b -> block = b, wallsOnly)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current radius/block values precomputed. The radius slider uses the 5-arg SliderOption constructor (step defaults to (max - min) / 200) with an int setter and a .display() no-op (display defaults to true); the "wall" BlockOption uses the wallsOnly predicate.
# Descriptor order follows the Java declaration order.
	var options: Array = filter_state.source_spawn_path_filter_options_state(3, "air").get("options")
	proof['options_size'] = options.size() == 2
	proof['options_radius_range'] = options[0].get("min") == 1.0 and options[0].get("max") == 20.0
	proof['options_radius_int'] = options[0].get("int") == true
	proof['options_radius_display'] = options[0].get("display") == true
	proof['options_radius_value'] = options[0].get("value") == 3
	proof['options_wall_filter'] = options[1].get("filter") == "wallsOnly"
	proof['options_first_name'] = options[0].get("name") == "radius"
	proof['options_second_name'] = options[1].get("name") == "wall"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SpawnPathFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
