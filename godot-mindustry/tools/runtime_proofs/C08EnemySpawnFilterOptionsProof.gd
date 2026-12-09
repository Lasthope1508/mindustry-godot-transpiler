extends Node

const filter_state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# EnemySpawnFilter.options() (N2642):
# EnemySpawnFilter.options() (EnemySpawnFilter.java:14-17):
#     public FilterOption[] options(){
#         return new SliderOption[]{
#             new SliderOption("amount", () -> amount, f -> amount = (int)f, 1, 10).display()
#         };
#     }
# Setter lambdas are NOT modeled: the frame carries the current amount precomputed. The .display() call is a no-op in effect: SliderOption.display defaults to true (FilterOption.java); the int setter casts with (int)f, recorded as "int": true in the descriptor.
# Descriptor order follows the Java declaration order.

	var options: Array = filter_state.source_enemy_spawn_filter_options_state(1).get("options")
	proof['options_size'] = options.size() == 1
	proof['options_amount_name'] = options[0].get("name") == "amount"
	proof['options_amount_int'] = options[0].get("int") == true
	proof['options_amount_display'] = options[0].get("display") == true
	proof['options_amount_range'] = options[0].get("min") == 1.0 and options[0].get("max") == 10.0
	proof['options_amount_value'] = options[0].get("value") == 1
	proof['options_amount_step'] = options[0].get("step") == (10.0 - 1.0) / 200.0
	proof['options_kind_slider'] = options[0].get("kind") == "slider"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08EnemySpawnFilterOptionsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
