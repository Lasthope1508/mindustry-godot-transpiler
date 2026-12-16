extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var packer: Dictionary = {"pages": ["a"], "count": 1}
	var r: Dictionary = state.source_mod_pack_sprites_state(packer)
	proof["mp_ops_empty"] = r.get("ops") == []
	proof["mp_packer_identity"] = is_same(r.get("packer"), packer)
	proof["mp_packer_untouched"] = packer.size() == 2 and packer.get("count") == 1 and packer.get("pages") == ["a"]
	proof["mp_null_packer_ok"] = state.source_mod_pack_sprites_state(null).get("packer") == null
	proof["mp_repeat_empty"] = state.source_mod_pack_sprites_state(packer).get("ops") == []
	proof["mp_no_error_key"] = not r.has("error")
	proof["mp_result_two_keys"] = r.size() == 2
	proof["mp_ops_is_array"] = r.get("ops") is Array
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModPackSpritesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
