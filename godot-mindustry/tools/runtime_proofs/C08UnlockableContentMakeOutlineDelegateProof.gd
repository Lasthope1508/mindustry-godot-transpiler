extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base: Dictionary = {"px": 1}
	var res: Dictionary = {"px": 2}
	var r: Dictionary = state.source_unlockable_content_make_outline_delegate_state({"found": true}, "copper-outline", "454545", true, base, res)
	proof["unlockable_content_make_outline_delegate_radius_four"] = r.get("outline_radius") == 4 and r.get("ops")[3].get("outline_radius") == 4
	proof["unlockable_content_make_outline_delegate_op_first"] = r.get("ops")[0] == {"op": "make_outline_delegate", "outline_radius": 4}
	var names: Array = []
	for op in r.get("ops"):
		names.append(op.get("op"))
	proof["unlockable_content_make_outline_delegate_named_ops"] = names == ["make_outline_delegate", "register_outlined", "packer_get", "outline", "check_bleed", "packer_add", "dispose"] and r.get("outlined") == true
	var rn: Dictionary = state.source_unlockable_content_make_outline_delegate_state({"found": false}, "copper-outline", "454545", true, base, res)
	proof["unlockable_content_make_outline_delegate_not_found"] = rn.get("ops").size() == 1 and rn.get("register_called") == false
	var rf: Dictionary = state.source_unlockable_content_make_outline_delegate_state({"found": true}, "copper-outline", "454545", false, base, res)
	proof["unlockable_content_make_outline_delegate_register_false"] = rf.get("ops").size() == 2 and rf.get("outlined") == false
	proof["unlockable_content_make_outline_delegate_identity"] = is_same(r.get("ops")[3].get("base"), base) and is_same(r.get("ops")[3].get("result"), res)
	proof["unlockable_content_make_outline_delegate_repeat"] = state.source_unlockable_content_make_outline_delegate_state({"found": true}, "copper-outline", "454545", true, base, res).get("outlined") == true
	proof["unlockable_content_make_outline_delegate_result_shape"] = r.keys().size() == 4 and r.has("ops") and r.has("outlined") and r.has("register_called") and r.has("outline_radius")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentMakeOutlineDelegateProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
