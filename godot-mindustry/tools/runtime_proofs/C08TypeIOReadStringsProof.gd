extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readStrings(Reads) (N2653):
	# TypeIO.java:1239-1246:
	# public static String[] readStrings(Reads read){
	# int length = read.ub();
	# var result = new String[length];
	# for(int j = 0; j < length; j++){
	# result[j] = readString(read);
	# }
	# return result;
	# }
	# Frame: the GD function receives the
	# already-read unsigned byte length and
	# the fully decoded string array the
	# nested readString calls would have
	# produced, already read; each cell is a
	# readString(Reads) result of the B1
	# slice, so a null cell is a legitimate
	# value.

	var strings: Array = ["copper", null, "lead"]
	var result: Dictionary = state.source_type_io_read_strings_state(3, strings)
	proof["strings_value_is_array"] = result.get("strings") == strings
	proof["strings_empty_is_empty"] = state.source_type_io_read_strings_state(0, []).get("strings") == []
	proof["strings_is_array"] = typeof(result.get("strings")) == TYPE_ARRAY
	proof["strings_returns_one_key_envelope"] = result.size() == 1 and result.has("strings")
	proof["strings_result_has_strings_key"] = result.has("strings")
	var again: Dictionary = state.source_type_io_read_strings_state(3, strings)
	proof["strings_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_strings_state(3, strings)
	proof["strings_stateless_across_calls"] = third == result
	proof["strings_null_cell_kept"] = result.get("strings")[1] == null and result.get("strings")[0] == "copper"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadStringsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
