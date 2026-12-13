extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Administration.setPlayerLimit(int) (N2751): settings-put descriptor: GD emits the single op [put, playerlimit, limit] with the key literal built in GD; no
	var r1: Dictionary = state.source_administration_set_player_limit_state(30)
	proof["set_limit_ops_put"] = r1.get("ops", []).size() == 1 and r1.get("ops")[0].size() == 3
	proof["set_limit_key_literal"] = r1.get("ops")[0][1] == "playerlimit"
	proof["set_limit_value"] = r1.get("ops")[0][2] == 30
	proof["set_limit_zero"] = state.source_administration_set_player_limit_state(0).get("ops")[0][2] == 0
	proof["set_limit_negative"] = state.source_administration_set_player_limit_state(-5).get("ops")[0][2] == -5
	proof["set_limit_large"] = state.source_administration_set_player_limit_state(100000).get("ops")[0][2] == 100000
	proof["set_limit_single_op"] = r1.get("ops", []).size() == 1
	proof["set_limit_op_kind_first"] = r1.get("ops")[0][0] == "put"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationSetPlayerLimitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
