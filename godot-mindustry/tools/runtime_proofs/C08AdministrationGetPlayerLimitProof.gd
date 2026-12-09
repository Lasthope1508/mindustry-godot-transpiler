extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Administration.getPlayerLimit() (N2616):
	# Administration.java:190-192:
	# public int getPlayerLimit(){
	# return Core.settings.getInt("playerlimit", headless ? 30 : 0);
	# Frame (C8-26 SLOT-A6): settings frame -- the frame supplies whether a "playerlimit" value is stored and its value, plus the headless flag; the GD function only applies the getInt default (30 headless, 0 otherwise).
	var stored: Dictionary = state.source_administration_get_player_limit_state(true, 42, true)
	proof["player_limit_stored_when_present"] = stored.get("player_limit", 0) == 42
	var headless_default: Dictionary = state.source_administration_get_player_limit_state(false, 0, true)
	proof["player_limit_default_30_when_absent_headless"] = headless_default.get("player_limit", 0) == 30
	var client_default: Dictionary = state.source_administration_get_player_limit_state(false, 0, false)
	proof["player_limit_default_0_when_absent_not_headless"] = client_default.get("player_limit", -1) == 0
	proof["player_limit_returns_one_key_envelope"] = stored.size() == 1 and stored.has("player_limit")
	proof["player_limit_result_has_player_limit_key"] = stored.has("player_limit")
	var again: Dictionary = state.source_administration_get_player_limit_state(true, 42, true)
	proof["player_limit_deterministic"] = again == stored
	var third: Dictionary = state.source_administration_get_player_limit_state(true, 42, true)
	proof["player_limit_stateless_across_calls"] = third == stored
	proof["player_limit_output_is_int"] = typeof(stored.get("player_limit")) == TYPE_INT
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationGetPlayerLimitProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
