extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_read_bytes_state("Rules", "ItemStack", "in", {"a": 1})
	proof["parse_first_typo_pinned"] = r.get("ops")[0] == ["parse_wihout_closing", "UBJsonReader", "in"]
	proof["read_value_second"] = r.get("ops")[1] == ["read_value", "Rules", "ItemStack"]
	proof["result_passthrough"] = r.get("result") == {"a": 1}
	proof["reader_ubjson"] = r.get("reader") == "UBJsonReader" and r.get("completed") == true
	var n: Dictionary = state.source_json_io_read_bytes_state("String", null, "in2", null)
	proof["null_result_kept"] = n.get("result") == null and n.get("ops")[1] == ["read_value", "String", null]
	var s: Dictionary = state.source_json_io_read_bytes_state("Seq", "Block", "in3", [1, 2])
	proof["seq_result"] = s.get("result") == [1, 2] and s.get("ops")[1][2] == "Block"
	proof["input_not_closed_op"] = not str(r.get("ops")).contains("close")
	proof["type_passthrough"] = s.get("ops")[1][1] == "Seq"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOReadBytesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
