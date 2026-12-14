extends Node

const state := preload("res://src/game/SourceRendererState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var both: Dictionary = state.source_renderer_resume_state(true, true)
	proof["renderer_resume_both_true_resumes"] = both.get("resumed") == true and both.get("ops") == [["bloom_resume"]]
	var setting_off: Dictionary = state.source_renderer_resume_state(false, true)
	proof["renderer_resume_setting_false_short_circuit"] = setting_off.get("guard_evaluated") == 1 and setting_off.get("resumed") == false
	var absent: Dictionary = state.source_renderer_resume_state(true, false)
	proof["renderer_resume_bloom_absent_no_resume"] = absent.get("resumed") == false and absent.get("ops", [1]).is_empty()
	proof["renderer_resume_guard_two_when_setting_true"] = both.get("guard_evaluated") == 2 and absent.get("guard_evaluated") == 2
	proof["renderer_resume_op_shape"] = both.get("ops", []).front() == ["bloom_resume"] and both.get("ops", []).size() == 1
	proof["renderer_resume_no_ops_when_blocked"] = setting_off.get("ops", [1]).is_empty() and absent.get("ops", [1]).is_empty()
	proof["renderer_resume_resumed_flag"] = both.get("resumed") == true and setting_off.get("resumed") == false and absent.get("resumed") == false
	var neither: Dictionary = state.source_renderer_resume_state(false, false)
	proof["renderer_resume_both_false_evaluated_one"] = neither.get("guard_evaluated") == 1 and neither.get("resumed") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08RendererResumeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
