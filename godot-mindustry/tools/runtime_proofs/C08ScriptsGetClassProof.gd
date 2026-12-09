extends Node

const scripts_state := preload("res://src/game/SourceScriptsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Scripts.getClass(Object) (N2631):
# Scripts.getClass(Object) (core/src/mindustry/mod/Scripts.java):
#     public Class<?> getClass(Object object){
#         return object == null ? null : object.getClass();
# Reflection: the frame hands the effective class name precomputed (the GenerateFilter.simpleName precedent); `class_name` is a GDScript keyword, so the parameter is `class_name_value`.

	proof["scripts_get_class_null_returns_null"] = scripts_state.source_scripts_get_class_state(false, "").get("class") == null
	proof["scripts_get_class_present_returns_name"] = scripts_state.source_scripts_get_class_state(true, "mindustry.mod.Mods").get("class") == "mindustry.mod.Mods"
	proof["scripts_get_class_present_other_name"] = scripts_state.source_scripts_get_class_state(true, "arc.util.Strings").get("class") == "arc.util.Strings"
	proof["scripts_get_class_null_type_is_nil"] = typeof(scripts_state.source_scripts_get_class_state(false, "x").get("class")) == TYPE_NIL
	proof["scripts_get_class_present_returns_string"] = typeof(scripts_state.source_scripts_get_class_state(true, "x").get("class")) == TYPE_STRING
	proof["scripts_get_class_ignores_name_when_absent"] = scripts_state.source_scripts_get_class_state(false, "mindustry.mod.Mods").get("class") == null
	var result: Dictionary = scripts_state.source_scripts_get_class_state(true, "mindustry.mod.Mods")
	proof["scripts_get_class_result_has_key"] = result.has("class")
	proof["scripts_get_class_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ScriptsGetClassProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
