extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.Config.set(Object) (N2751): settings-put descriptor + changed-callback flag: GD emits ops [put, key, value] then [changed] in Java order (
	var value := {"nested": 1}
	var r1: Dictionary = state.source_administration_config_set_state("strict", value)
	proof["config_set_put_before_changed"] = r1.get("ops")[0][0] == "put" and r1.get("ops")[1][0] == "changed"
	proof["config_set_key"] = r1.get("ops")[0][1] == "strict"
	proof["config_set_value_identity"] = is_same(r1.get("ops")[0][2], value)
	proof["config_set_changed_called"] = r1.get("changed_called") == true
	var r2: Dictionary = state.source_administration_config_set_state("strict", null)
	proof["config_set_null_value"] = r2.get("ops")[0][2] == null and r2.get("changed_called") == true
	proof["config_set_string_value"] = state.source_administration_config_set_state("name", "x").get("ops")[0][2] == "x"
	proof["config_set_ops_size"] = r1.get("ops", []).size() == 2
	proof["config_set_bool_value"] = state.source_administration_config_set_state("strict", true).get("ops")[0][2] == true

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationConfigSetProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
