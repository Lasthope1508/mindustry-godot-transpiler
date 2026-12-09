extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readClientPlans(Reads) (N2654):
	# TypeIO.java:621-641:
	# public static ClientBuildPlans readClientPlans(Reads read){
	# short amount = read.s();
	# if(amount == 0) return null;
	# if(amount > maxPlayerPreviewPlans) throw new RuntimeException("Too many plans: " + amount);
	# var result = new ClientBuildPlans();
	# result.ensureCapacity(Math.min(amount, maxPlayerPreviewPlans));
	# for(int i = 0; i < amount; i++){
	# int x = read.us();
	# int y = read.us();
	# Block block = Vars.content.block(read.us());
	# if(block == null) throw new ArcRuntimeException("Invalid block ID in block plans! Client is likely using an incorrectly configured mod.");
	# int rotation = (block.rotate ? read.b() : 0);
	# Object config = readClientPlanConfig(read);
	# BuildPlan plan = new BuildPlan(x, y, rotation, block, config);
	# result.add(plan);
	# }
	# return result;
	# }
	# Frame: the GD function receives the
	# already-read short amount, the
	# maxPlayerPreviewPlans cap and the fully
	# decoded plan array the loop would have
	# built, already read. The two Java throws
	# are error envelopes, not throws.

	var plans: Array = [{"x": 3, "y": 4, "block": "copper-wall", "rotation": 1, "config": 5}, {"x": 10, "y": 20, "block": "duo", "rotation": 0, "config": null}]
	var result: Dictionary = state.source_type_io_read_client_plans_state(2, 1000, plans)
	proof["client_plans_zero_is_null"] = state.source_type_io_read_client_plans_state(0, 1000, []).get("plans") == null
	var too_many: Dictionary = state.source_type_io_read_client_plans_state(1001, 1000, [])
	proof["client_plans_too_many_is_error"] = too_many.get("plans") == null and too_many.get("error") == "Too many plans: 1001"
	var bad_block: Dictionary = state.source_type_io_read_client_plans_state(1, 1000, [{"x": 0, "y": 0, "block": null, "rotation": 0, "config": null}])
	proof["client_plans_invalid_block_is_error"] = bad_block.get("plans") == null and bad_block.get("error") == "Invalid block ID in block plans! Client is likely using an incorrectly configured mod."
	proof["client_plans_valid_is_plans"] = result.get("plans") == plans and result.get("error") == null
	proof["client_plans_returns_two_key_envelope"] = result.size() == 2 and result.has("plans") and result.has("error")
	var again: Dictionary = state.source_type_io_read_client_plans_state(2, 1000, plans)
	proof["client_plans_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_client_plans_state(2, 1000, plans)
	proof["client_plans_stateless_across_calls"] = third == result
	proof["client_plans_entries_have_config"] = result.get("plans")[0].get("config") == 5 and result.get("plans")[1].get("block") == "duo" and result.get("plans")[0].get("rotation") == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadClientPlansProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
