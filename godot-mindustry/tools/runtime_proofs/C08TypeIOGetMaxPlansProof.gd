extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.getMaxPlans(Queue) (N2655):
	# TypeIO.java:474-497:
	# public static int getMaxPlans(Queue<BuildPlan> plans){
	# int used = Math.min(plans.size, maxSyncedPlans);
	# int totalLength = 0;
	# for(int i = 0; i < used; i++){
	# BuildPlan plan = plans.get(i);
	# if(plan.config instanceof byte[] b){
	# totalLength += b.length;
	# }
	# if(plan.config instanceof String b){
	# totalLength += b.length();
	# }
	# if(totalLength > 500){
	# used = i + 1;
	# break;
	# }
	# }
	# return used;
	# }
	# Frame: the plan count, the maxSyncedPlans cap
	# (TypeIO.java:40, 20) and the per-plan config
	# descriptors are precomputed; GD replicates the
	# loop exactly, including the early stop once the
	# total passes 500.

	var configs: Array = [{"kind": "bytes", "length": 300}, {"kind": "string", "length": 300}, {"kind": "other", "length": 0}]
	var result: Dictionary = state.source_type_io_get_max_plans_state(3, 20, configs)
	proof["used_empty_is_zero"] = state.source_type_io_get_max_plans_state(0, 20, []).get("used") == 0
	var many: Array = []
	for i in range(30):
		many.append({"kind": "other", "length": 0})
	proof["used_caps_at_max_synced"] = state.source_type_io_get_max_plans_state(30, 20, many).get("used") == 20
	proof["used_counts_byte_and_string_config"] = result.get("used") == 2
	var five: Array = []
	for i in range(5):
		five.append({"kind": "bytes", "length": 200})
	proof["used_stops_over_500"] = state.source_type_io_get_max_plans_state(5, 20, five).get("used") == 3
	proof["used_returns_one_key_envelope"] = result.size() == 1 and result.has("used")
	proof["used_result_has_used_key"] = result.has("used")
	var again: Dictionary = state.source_type_io_get_max_plans_state(3, 20, configs)
	proof["used_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_get_max_plans_state(3, 20, configs)
	proof["used_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOGetMaxPlansProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
