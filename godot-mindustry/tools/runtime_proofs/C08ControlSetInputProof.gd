extends Node

const state := preload("res://src/game/SourceGameHeadlessState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Control.setInput(InputHandler) (N2750, core/src/mindustry/core/Control.java)
	var old_input: Dictionary = {"kind": "desktop"}
	var new_input: Dictionary = {"kind": "mobile"}
	var block: Dictionary = {"name": "conveyor"}
	var r: Dictionary = state.source_control_set_input_state(old_input, new_input, block, true)
	var ops: Array = r.get("ops")
	proof["check_remove_then_add"] = ops.size() == 2 and ops[0][0] == "remove" and ops[1][0] == "add"
	var absent: Dictionary = state.source_control_set_input_state(old_input, new_input, block, false)
	proof["check_no_add_when_absent"] = absent.get("ops").size() == 1 and absent.get("ops")[0][0] == "remove"
	proof["check_block_carry_over"] = is_same(r.get("block"), block)
	var null_block: Dictionary = state.source_control_set_input_state(old_input, new_input, null, true)
	proof["check_null_block_carries"] = null_block.get("block") == null and null_block.get("ops").size() == 2
	proof["check_input_is_new"] = is_same(r.get("input"), new_input)
	proof["check_old_identity_in_remove"] = is_same(ops[0][1], old_input)
	proof["check_new_identity_in_add"] = is_same(ops[1][1], new_input)
	proof["check_result_keys"] = r.keys() == ["input", "block", "ops"]

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ControlSetInputProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
