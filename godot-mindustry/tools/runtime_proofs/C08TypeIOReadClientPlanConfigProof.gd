extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readClientPlanConfig(Reads) (N2654):
	# TypeIO.java:643-655:
	# static @Nullable Object readClientPlanConfig(Reads read){
	# byte type = read.b();
	# return switch(type){
	# case 0 -> null;
	# case 1 -> read.i();
	# case 2 -> read.l();
	# case 3 -> read.f();
	# case 5 -> content.getByID(ContentType.all[read.b()], read.s());
	# case 10 -> read.bool();
	# case 11 -> read.d();
	# default -> throw new IllegalArgumentException("Unknown plan config object type: " + type);
	# };
	# }
	# Frame: the GD function receives the
	# already-read type byte and the precomputed
	# resolved value for that branch (the nested
	# readXxx calls and the content.getByID callee
	# are NOT ported); type 0 carries no value and
	# the result is null. The unknown-type branch
	# is an error envelope, not a throw.

	var result: Dictionary = state.source_type_io_read_client_plan_config_state(0, null)
	proof["client_plan_config_null_is_null"] = result.get("config") == null and result.get("error") == null
	proof["client_plan_config_int_is_int"] = state.source_type_io_read_client_plan_config_state(1, 42).get("config") == 42
	proof["client_plan_config_content_is_name"] = state.source_type_io_read_client_plan_config_state(5, "copper-wall").get("config") == "copper-wall"
	proof["client_plan_config_bool_is_bool"] = state.source_type_io_read_client_plan_config_state(10, true).get("config") == true
	var unknown: Dictionary = state.source_type_io_read_client_plan_config_state(4, null)
	proof["client_plan_config_unknown_is_error"] = unknown.get("config") == null and unknown.get("error") == "Unknown plan config object type: 4"
	proof["client_plan_config_returns_two_key_envelope"] = result.size() == 2 and result.has("config") and result.has("error")
	var again: Dictionary = state.source_type_io_read_client_plan_config_state(0, null)
	proof["client_plan_config_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_client_plan_config_state(0, null)
	proof["client_plan_config_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadClientPlanConfigProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
