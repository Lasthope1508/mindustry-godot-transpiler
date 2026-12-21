extends Node

const state := preload("res://src/game/SourceJsonIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_json_io_write_bytes_state({"a": 1}, "Rules", "ItemStack", "out", "ubjson-bytes")
	proof["set_writer_first"] = r.get("ops")[0] == ["set_writer", "UBJsonWriter", "out"]
	proof["write_value_second"] = r.get("ops")[1] == ["write_value", {"a": 1}, "Rules", "ItemStack"]
	proof["known_type_from_value"] = r.get("known_type") == "Rules"
	proof["writer_is_ubjson"] = r.get("writer") == "UBJsonWriter"
	proof["written_passthrough"] = r.get("written") == "ubjson-bytes" and r.get("completed") == true
	var n: Dictionary = state.source_json_io_write_bytes_state(null, "Rules", null, "out2", "null-bytes")
	proof["null_value_null_known_type"] = n.get("known_type") == null and n.get("ops")[1] == ["write_value", null, null, null]
	proof["null_still_sets_writer"] = n.get("ops")[0] == ["set_writer", "UBJsonWriter", "out2"]
	var e: Dictionary = state.source_json_io_write_bytes_state([1, 2], "Seq", null, "out3", "seq-bytes")
	proof["element_type_passthrough"] = e.get("ops")[1][3] == null and e.get("known_type") == "Seq"
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08JsonIOWriteBytesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
