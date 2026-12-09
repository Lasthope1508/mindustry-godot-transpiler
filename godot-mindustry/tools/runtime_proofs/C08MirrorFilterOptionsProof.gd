extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# MirrorFilter.options() (N2642):
# MirrorFilter.options() (MirrorFilter.java:20-24):
#     public FilterOption[] options(){
#         return new FilterOption[]{
#             new SliderOption("angle", () -> angle, f -> angle = (int)f, 0, 360, 15),
#             new ToggleOption("rotate", () -> rotate, f -> rotate = f)
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current angle/rotate values precomputed. The angle slider uses the 6-arg SliderOption constructor with explicit step 15 and an int setter; the rotate ToggleOption carries no display/min/max fields.
# Descriptor order follows the Java declaration order.

	var options: Array = filter_state.source_mirror_filter_options_state(45, false).get("options")
	proof['options_size'] = options.size() == 2
	proof['options_angle_name'] = options[0].get("name") == "angle"
	proof['options_angle_step'] = options[0].get("step") == 15.0
	proof['options_angle_int'] = options[0].get("int") == true
	proof['options_angle_range'] = options[0].get("min") == 0.0 and options[0].get("max") == 360.0
	proof['options_angle_value'] = options[0].get("value") == 45
	proof['options_rotate_kind'] = options[1].get("kind") == "toggle"
	proof['options_rotate_value'] = options[1].get("value") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MirrorFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
