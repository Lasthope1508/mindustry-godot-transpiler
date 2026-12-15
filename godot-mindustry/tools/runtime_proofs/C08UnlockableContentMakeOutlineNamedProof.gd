extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var base: Dictionary = {"px": 1}
	var res: Dictionary = {"px": 2}
	var r: Dictionary = state.source_unlockable_content_make_outline_named_state({"found": true}, "copper-outline", "454545", 4, true, base, res)
	var rn: Dictionary = state.source_unlockable_content_make_outline_named_state({"found": false}, "copper-outline", "454545", 4, true, base, res)
	proof["unlockable_content_make_outline_named_not_found_no_register"] = rn.get("ops") == [] and rn.get("register_called") == false
	var rf: Dictionary = state.source_unlockable_content_make_outline_named_state({"found": true}, "copper-outline", "454545", 4, false, base, res)
	proof["unlockable_content_make_outline_named_register_false"] = rf.get("ops").size() == 1 and rf.get("outlined") == false and rf.get("register_called") == true
	var names: Array = []
	for op in r.get("ops"):
		names.append(op.get("op"))
	proof["unlockable_content_make_outline_named_ops_order"] = names == ["register_outlined", "packer_get", "outline", "check_bleed", "packer_add", "dispose"]
	proof["unlockable_content_make_outline_named_main_page"] = r.get("ops")[4].get("page") == "main" and r.get("ops")[4].get("name") == "copper-outline"
	proof["unlockable_content_make_outline_named_identity"] = is_same(r.get("ops")[2].get("base"), base) and is_same(r.get("ops")[2].get("result"), res)
	proof["unlockable_content_make_outline_named_dispose_last"] = r.get("ops")[5] == {"op": "dispose", "result": res}
	proof["unlockable_content_make_outline_named_repeat"] = state.source_unlockable_content_make_outline_named_state({"found": true}, "copper-outline", "454545", 4, true, base, res).get("outlined") == true
	proof["unlockable_content_make_outline_named_result_shape"] = r.keys().size() == 3 and r.has("ops") and r.has("outlined") and r.has("register_called")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UnlockableContentMakeOutlineNamedProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
