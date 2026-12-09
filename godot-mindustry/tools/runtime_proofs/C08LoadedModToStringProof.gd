extends Node

const mods_state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# Mods.LoadedMod.toString() (N2644):
# Mods.LoadedMod.toString() (Mods.java:1410-1415):
#     public String toString(){
#         return "LoadedMod{" +
#         "file=" + file +
#         ", root=" + root +
#         ", name='" + name + '\'' +
#         '}';
#     }
# Frame: Fi file/root arrive precomputed as their path
# Strings; name is the internal lower-case dash name.

	proof['to_string_value'] = mods_state.source_loaded_mod_to_string_state("mods/test.zip", "mods/test.zip/contents", "test-mod").get("to_string") == "LoadedMod{file=mods/test.zip, root=mods/test.zip/contents, name='test-mod'}"
	proof['to_string_is_string'] = typeof(mods_state.source_loaded_mod_to_string_state("mods/test.zip", "mods/test.zip/contents", "test-mod").get("to_string")) == TYPE_STRING
	proof['to_string_idempotent'] = mods_state.source_loaded_mod_to_string_state("mods/test.zip", "mods/test.zip/contents", "test-mod") == mods_state.source_loaded_mod_to_string_state("mods/test.zip", "mods/test.zip/contents", "test-mod")
	proof['to_string_returns_string'] = typeof(mods_state.source_loaded_mod_to_string_state("mods/test.zip", "mods/test.zip/contents", "test-mod").get("to_string")) == TYPE_STRING
	proof['to_string_result_has_key'] = mods_state.source_loaded_mod_to_string_state("mods/test.zip", "mods/test.zip/contents", "test-mod").has("to_string")
	proof['to_string_result_size_one'] = mods_state.source_loaded_mod_to_string_state("mods/test.zip", "mods/test.zip/contents", "test-mod").size() == 1
	proof['to_string_same_file_root'] = mods_state.source_loaded_mod_to_string_state("mods/folder", "mods/folder", "folder-mod").get("to_string") == "LoadedMod{file=mods/folder, root=mods/folder, name='folder-mod'}"
	proof['to_string_name_dash'] = mods_state.source_loaded_mod_to_string_state("mods/a.jar", "mods/a.jar", "my-mod").get("to_string") == "LoadedMod{file=mods/a.jar, root=mods/a.jar, name='my-mod'}"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08LoadedModToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
