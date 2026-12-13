extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# Mods.resolveRoot(Fi) (N2754): is_mac/is_zip and the fi.list() descriptors are precomputed; GD emits the mac .DS_Store delete op only for non-zip roots and applies the single-directory-child rule with identity passthrough.
	var fi: Dictionary = {"id": "root"}
	var child: Dictionary = {"id": "child"}
	var r0: Dictionary = state.source_mods_resolve_root_state(false, false, fi, [{"file": child, "is_directory": true}])
	proof["resolve_root_single_dir_child"] = is_same(r0.get("root"), child)
	var r1: Dictionary = state.source_mods_resolve_root_state(false, false, fi, [{"file": child, "is_directory": false}])
	proof["resolve_root_single_file_keeps_fi"] = is_same(r1.get("root"), fi)
	var r2: Dictionary = state.source_mods_resolve_root_state(false, false, fi, [{"file": child, "is_directory": true}, {"file": fi, "is_directory": true}])
	proof["resolve_root_two_children_keeps_fi"] = is_same(r2.get("root"), fi)
	proof["resolve_root_empty_keeps_fi"] = is_same(state.source_mods_resolve_root_state(false, false, fi, []).get("root"), fi)
	proof["resolve_root_mac_delete_op"] = state.source_mods_resolve_root_state(true, false, fi, []).get("ops") == [["delete", ".DS_Store"]]
	proof["resolve_root_mac_zip_no_delete"] = state.source_mods_resolve_root_state(true, true, fi, []).get("ops") == []
	proof["resolve_root_non_mac_no_delete"] = state.source_mods_resolve_root_state(false, false, fi, []).get("ops") == []
	proof["resolve_root_identity_passthrough"] = is_same(r0.get("root"), child) and not is_same(r0.get("root"), fi)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsResolveRootProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
