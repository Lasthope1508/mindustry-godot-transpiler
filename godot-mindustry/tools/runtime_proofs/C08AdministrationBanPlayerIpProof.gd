extends Node

const state := preload("res://src/game/SourceAdministrationState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")

func _ready() -> void:
	var proof: Dictionary = {}
	var s1 := {"modified": false, "banned_ips": ["10.0.0.1"], "player_info": {"u": {"id": "u", "ips": ["10.0.0.1"], "banned": false}}}
	var r1: Dictionary = state.source_administration_ban_player_ip_state("10.0.0.1", s1)
	proof["duplicate_returns_false"] = r1.get("banned") == false and r1.get("event_fired") == false and s1.get("modified") == false
	var s2 := {"modified": false, "banned_ips": [], "player_info": {"u": {"id": "u", "ips": ["10.0.0.2"], "banned": false}, "v": {"id": "v", "ips": ["other"], "banned": false}}}
	var r2: Dictionary = state.source_administration_ban_player_ip_state("10.0.0.2", s2)
	proof["matching_infos_banned"] = s2["player_info"]["u"]["banned"] == true and s2["player_info"]["v"]["banned"] == false
	proof["new_ip_saved"] = r2.get("banned") == true and r2.get("modified") == true and s2["banned_ips"] == ["10.0.0.2"]
	proof["event_fired"] = r2.get("event_fired") == true
	proof["state_identity"] = is_same(r2.get("state"), s2)
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08AdministrationBanPlayerIpProof", proof)
	if "--headless" in OS.get_cmdline_args(): get_tree().quit(proof_state.exit_code(proof))
