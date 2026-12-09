extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readContent(Reads) (N2650):
	# TypeIO.java:1078-1081:
	# public static Content readContent(Reads read){
	# byte id = read.b();
	# return content.getByID(ContentType.all[id], read.s());
	# Frame: the GD function receives the
	# already-read type byte, the already-read
	# short, and the content name the frame
	# resolved from content.getByID -- there is
	# no stream in GD.

	var result: Dictionary = state.source_type_io_read_content_state(0, 5, "copper")
	proof["content_value_is_name"] = result.get("content") == "copper"
	proof["content_returns_one_key_envelope"] = result.size() == 1 and result.has("content")
	proof["content_result_has_content_key"] = result.has("content")
	var again: Dictionary = state.source_type_io_read_content_state(0, 5, "copper")
	proof["content_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_content_state(0, 5, "copper")
	proof["content_stateless_across_calls"] = third == result
	proof["content_second_type_is_name"] = state.source_type_io_read_content_state(4, 2, "water").get("content") == "water"
	proof["content_null_is_null"] = state.source_type_io_read_content_state(1, 99, null).get("content") == null
	proof["content_zero_id_is_name"] = state.source_type_io_read_content_state(1, 0, "air").get("content") == "air"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
