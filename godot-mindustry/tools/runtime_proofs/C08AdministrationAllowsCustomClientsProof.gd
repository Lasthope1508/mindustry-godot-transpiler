extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.allowsCustomClients() (N2616):
	# Administration.java:202-204:
	# public boolean allowsCustomClients(){
	# return Config.allowCustomClients.bool();
	# Frame (C8-26 SLOT-A6): Config.bool() is a settings read; the frame supplies the already-resolved bool directly -- this slice does NOT wait for the A7 Config port.
	var result: Dictionary = state.source_administration_allows_custom_clients_state(true)
	proof["custom_clients_true_case"] = result.get("allows_custom_clients", false) == true
	var absent: Dictionary = state.source_administration_allows_custom_clients_state(false)
	proof["custom_clients_false_case"] = absent.get("allows_custom_clients", true) == false
	proof["custom_clients_returns_one_key_envelope"] = result.size() == 1 and result.has("allows_custom_clients")
	proof["custom_clients_result_has_allows_custom_clients_key"] = result.has("allows_custom_clients")
	var again: Dictionary = state.source_administration_allows_custom_clients_state(true)
	proof["custom_clients_deterministic"] = again == result
	var third: Dictionary = state.source_administration_allows_custom_clients_state(true)
	proof["custom_clients_stateless_across_calls"] = third == result
	proof["custom_clients_output_is_bool"] = typeof(result.get("allows_custom_clients")) == TYPE_BOOL
	proof["custom_clients_envelope_keys_exact"] = result.keys() == ["allows_custom_clients"]
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationAllowsCustomClientsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
