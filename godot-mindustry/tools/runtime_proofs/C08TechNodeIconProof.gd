extends Node

const state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var icon: Dictionary = {"region": "copper"}
	var ui: Dictionary = {"region": "copper-ui"}
	var r: Dictionary = state.source_tech_node_icon_state(icon, ui)
	proof["tech_node_icon_present_identity"] = is_same(r.get("icon"), icon)
	var rn: Dictionary = state.source_tech_node_icon_state(null, ui)
	proof["tech_node_icon_null_creates"] = rn.get("icon") is Dictionary and rn.get("icon").get("texture_region_drawable") != null
	proof["tech_node_icon_ui_icon_identity"] = is_same(rn.get("icon").get("texture_region_drawable"), ui)
	proof["tech_node_icon_created_flag"] = r.get("created") == false and rn.get("created") == true
	var rr: Dictionary = state.source_tech_node_icon_state(null, ui)
	proof["tech_node_icon_repeat_created"] = rr.get("created") == true and not is_same(rr.get("icon"), rn.get("icon"))
	var rz: Dictionary = state.source_tech_node_icon_state(null, null)
	proof["tech_node_icon_null_ui_icon"] = rz.get("created") == true and rz.get("icon").get("texture_region_drawable") == null
	proof["tech_node_icon_result_shape"] = r.keys().size() == 2 and r.has("icon") and r.has("created")
	proof["tech_node_icon_dict_unchanged"] = icon == {"region": "copper"} and ui == {"region": "copper-ui"}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechNodeIconProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
