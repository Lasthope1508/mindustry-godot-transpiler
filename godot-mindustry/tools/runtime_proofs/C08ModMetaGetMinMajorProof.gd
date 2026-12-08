extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ModMeta.getMinMajor() (N2627):
	# ModMeta.getMinMajor() (Mods.java:1466-1470):
	#     public int getMinMajor(){
	#         String ver = minGameVersion == null ? "0" : minGameVersion;
	#         int dot = ver.indexOf(".");
	#         return dot != -1 ? Strings.parseInt(ver.substring(0, dot), 0) : Strings.parseInt(ver, 0);
	#     }
	# TRAP (parseInt, not to_int): arc Strings.parseInt returns the
	# default 0 for ANY string that is not a pure integer, while GD
	# to_int() reads a numeric prefix ("12a" -> 12).

	# A null version falls back to "0" and parses to 0.
	proof["min_major_null_is_zero"] = state.source_mod_meta_get_min_major_state(null).get("min_major") == 0

	# A plain version parses directly.
	proof["min_major_plain_8"] = state.source_mod_meta_get_min_major_state("8").get("min_major") == 8

	# A dotted version parses only the part before the first dot.
	proof["min_major_dotted_8_1"] = state.source_mod_meta_get_min_major_state("8.1").get("min_major") == 8

	# Only the first dot matters -- the rest is ignored.
	proof["min_major_triple_154_2_3"] = state.source_mod_meta_get_min_major_state("154.2.3").get("min_major") == 154

	# A non-numeric version parses to the default 0.
	proof["min_major_abc_is_zero"] = state.source_mod_meta_get_min_major_state("abc").get("min_major") == 0

	# An empty version parses to the default 0.
	proof["min_major_empty_is_zero"] = state.source_mod_meta_get_min_major_state("").get("min_major") == 0

	# A trailing letter makes the whole head non-numeric -- the
	# trap: GD to_int("12a") would read 12, arc parseInt gives 0.
	proof["min_major_12a_is_zero"] = state.source_mod_meta_get_min_major_state("12a").get("min_major") == 0

	# The value is a real int, not a float.
	var result: Dictionary = state.source_mod_meta_get_min_major_state("8.1")
	proof["min_major_returns_int_not_float"] = typeof(result.get("min_major")) == TYPE_INT

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModMetaGetMinMajorProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
