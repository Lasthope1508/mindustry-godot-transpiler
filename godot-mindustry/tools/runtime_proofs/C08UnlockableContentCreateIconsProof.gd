extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var packer: Dictionary = {"regions": ["a"]}
	var r: Dictionary = state.source_unlockable_content_create_icons_state(packer)
	proof["unlockable_content_create_icons_no_ops"] = r.get("ops") == []
	proof["unlockable_content_create_icons_identity"] = is_same(r.get("packer"), packer)
	proof["unlockable_content_create_icons_unchanged"] = packer == {"regions": ["a"]}
	var rn: Dictionary = state.source_unlockable_content_create_icons_state(null)
	proof["unlockable_content_create_icons_null"] = rn.get("packer") == null and rn.get("ops") == []
	var r2: Dictionary = state.source_unlockable_content_create_icons_state(packer)
	proof["unlockable_content_create_icons_repeat"] = r2.get("ops") == [] and is_same(r2.get("packer"), packer)
	var rs: Dictionary = state.source_unlockable_content_create_icons_state("packer")
	proof["unlockable_content_create_icons_string"] = rs.get("packer") == "packer" and rs.get("ops") == []
	proof["unlockable_content_create_icons_fresh_ops"] = not is_same(r.get("ops"), r2.get("ops"))
	proof["unlockable_content_create_icons_result_shape"] = r.keys().size() == 2 and r.has("packer") and r.has("ops")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentCreateIconsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
