extends Node

const state := preload("res://src/game/SourceGenerateFilterState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- LogicFilter.apply(Tiles, GenerateInput) (N2748, maps/filters/LogicFilter.java)
	var code: Dictionary = {"src": "print 1"}
	var r: Dictionary = state.source_logic_filter_apply_state(code, true)
	var ops: Array = r.get("ops")
	proof["logic_ops_order"] = ops.size() == 2 and ops[0] == ["logic_vars_update"] and ops[1][0] == "run_logic_script"
	proof["logic_code_passthrough"] = is_same(ops[1][1], code)
	var null_code: Dictionary = state.source_logic_filter_apply_state(null, false)
	proof["logic_null_code"] = null_code.get("ops")[1][1] == null
	proof["logic_loop_true"] = ops[1][3] == true
	proof["logic_loop_false"] = null_code.get("ops")[1][3] == false
	proof["logic_max_instructions"] = ops[1][2] == 6250000
	proof["logic_code_identity"] = is_same(r.get("ops")[1][1], code) and not is_same(r.get("ops"), null_code.get("ops"))
	proof["logic_result_keys"] = r.keys() == ["ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LogicFilterApplyProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
