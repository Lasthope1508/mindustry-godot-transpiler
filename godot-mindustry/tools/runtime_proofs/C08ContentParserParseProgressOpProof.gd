extends Node

const state := preload("res://src/game/SourceContentParserState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base: Dictionary = {"token": "base"}
	var r0: Dictionary = state.source_content_parser_parse_progress_op_state(base, "inv", {"values": {}})
	proof["parse_progress_op_inv"] = r0.get("progress").get("op") == "inv" and r0.get("progress").get("args").is_empty() and is_same(r0.get("progress").get("base"), base)
	var r1: Dictionary = state.source_content_parser_parse_progress_op_state(base, "delay", {"values": {"amount": 0.25}})
	proof["parse_progress_op_delay"] = r1.get("progress").get("args") == [0.25]
	var r2: Dictionary = state.source_content_parser_parse_progress_op_state(base, "sustain", {"values": {"sustain": 0.5}})
	proof["parse_progress_op_sustain_defaults"] = r2.get("progress").get("args") == [0.0, 0.0, 0.5]
	var r3: Dictionary = state.source_content_parser_parse_progress_op_state(base, "add", {"values": {"amount": 1.5}})
	proof["parse_progress_op_add_amount"] = r3.get("progress").get("args") == [1.5]
	var other: Dictionary = {"token": "other"}
	var r4: Dictionary = state.source_content_parser_parse_progress_op_state(base, "add", {"values": {}, "other": other})
	proof["parse_progress_op_add_other"] = is_same(r4.get("progress").get("args")[0], other)
	var r5: Dictionary = state.source_content_parser_parse_progress_op_state(base, "sin", {"values": {"scl": 2.0, "mag": 3.0}})
	proof["parse_progress_op_sin_offset_default"] = r5.get("progress").get("args") == [0.0, 2.0, 3.0]
	var interp: Dictionary = {"token": "interp"}
	var r6: Dictionary = state.source_content_parser_parse_progress_op_state(base, "curve", {"values": {"interp": "smooth"}, "interp": interp})
	proof["parse_progress_op_curve_interp"] = is_same(r6.get("progress").get("args")[0], interp)
	var r7: Dictionary = state.source_content_parser_parse_progress_op_state(base, "bogus", {"values": {}})
	proof["parse_progress_op_unknown_throws"] = r7.get("throws") and r7.get("error_message") == "Unknown operation 'bogus', check PartProgress class for a list of methods."
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentParserParseProgressOpProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
