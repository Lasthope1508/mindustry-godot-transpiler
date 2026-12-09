extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readStringArray(Reads) (N2652):
	# TypeIO.java:1259-1271:
	# public static String[][] readStringArray(Reads read){
	# int rows = read.ub();
	# String[][] strings = new String[rows][];
	# for(int i = 0; i < rows; i++){
	# int columns = read.ub();
	# strings[i] = new String[columns];
	# for(int j = 0; j < columns; j++){
	# strings[i][j] = readString(read);
	# }
	# }
	# return strings;
	# }
	# Frame: the GD function receives the
	# already-read row count and the fully
	# decoded 2D string array the Reads stream
	# would have produced, already read; each
	# cell is a readString(Reads) result of
	# this same slice, so a null cell is a
	# legitimate value.

	var strings: Array = [["a", null], []]
	var result: Dictionary = state.source_type_io_read_string_array_state(2, strings)
	proof["string_array_value_is_array"] = result.get("strings") == strings
	proof["string_array_empty_is_empty"] = state.source_type_io_read_string_array_state(0, []).get("strings") == []
	proof["string_array_is_array"] = typeof(result.get("strings")) == TYPE_ARRAY
	proof["string_array_returns_one_key_envelope"] = result.size() == 1 and result.has("strings")
	proof["string_array_result_has_strings_key"] = result.has("strings")
	var again: Dictionary = state.source_type_io_read_string_array_state(2, strings)
	proof["string_array_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_string_array_state(2, strings)
	proof["string_array_stateless_across_calls"] = third == result
	proof["string_array_null_cell_kept"] = result.get("strings")[0][1] == null and result.get("strings")[1] == []

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadStringArrayProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
