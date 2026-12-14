extends Node

const state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var err: Dictionary = {"msg": "boom"}
	var ok: Dictionary = state.source_net_client_set_rule_state("waveSpacing", "12", "", null)
	proof["set_rule_ops_order"] = ok.get("ops") == [["tmp_child_null"], ["tmp_add_child", "waveSpacing", "12"], ["read_field", "waveSpacing"]]
	proof["set_rule_no_log_on_success"] = ok.get("logged") == false and ok.get("error") == null
	var parse: Dictionary = state.source_net_client_set_rule_state("waveSpacing", "{bad", "parse", err)
	proof["set_rule_parse_throw_stops"] = parse.get("ops", []).size() == 2 and parse.get("ops")[1] == ["log_err", "Failed to read rule", err]
	proof["set_rule_parse_throw_logs"] = parse.get("logged") == true
	var readf: Dictionary = state.source_net_client_set_rule_state("waveSpacing", "12", "read_field", err)
	proof["set_rule_read_field_throw_keeps_ops"] = readf.get("ops", []).size() == 4 and readf.get("ops")[2] == ["read_field", "waveSpacing"]
	proof["set_rule_read_field_throw_logs"] = readf.get("logged") == true and readf.get("ops")[3][1] == "Failed to read rule"
	proof["set_rule_error_token_identity"] = is_same(readf.get("error"), err)
	proof["set_rule_rule_echoed"] = ok.get("rule") == "waveSpacing"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08NetClientSetRuleProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
