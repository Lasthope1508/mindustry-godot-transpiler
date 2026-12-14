extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

func _ready() -> void:
	var proof: Dictionary = {}
	var s1 := {"modified": false, "player_info": {"u": {"id": "u", "banned": true}}}
	var r1: Dictionary = state.source_administration_ban_player_id_state("u", s1)
	proof["duplicate_returns_false"] = r1.get("banned") == false and r1.get("event_fired") == false and s1.get("modified") == false
	var s2 := {"modified": false, "player_info": {}}
	var r2: Dictionary = state.source_administration_ban_player_id_state("new", s2)
	proof["new_id_banned"] = s2["player_info"]["new"]["banned"] == true
	proof["new_id_saved"] = r2.get("banned") == true and r2.get("modified") == true
	proof["event_fired"] = r2.get("event_fired") == true
	proof["state_identity"] = is_same(r2.get("state"), s2)
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationBanPlayerIdProof", proof)
	if "--headless" in OS.get_cmdline_args(): get_tree().quit(proof_state.exit_code(proof))
