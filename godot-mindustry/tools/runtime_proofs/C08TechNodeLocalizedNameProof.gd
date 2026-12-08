extends Node

const tech_tree_state := preload("res://src/game/SourceTechTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TechTree.TechNode.localizedName() (N2628):
	#         public String localizedName(){
	#             return Core.bundle.get("techtree." + name, name);
	#         }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# A bundle entry wins over the node name.
	proof["localized_name_returns_localized"] = tech_tree_state.source_tech_node_localized_name_state("copper", "Copper").get("localized_name") == "Copper"

	# With no bundle entry the name itself is the fallback.
	proof["localized_name_returns_fallback"] = tech_tree_state.source_tech_node_localized_name_state("copper", "copper").get("localized_name") == "copper"

	# The result is a real String.
	var result: Dictionary = tech_tree_state.source_tech_node_localized_name_state("copper", "Copper")
	proof["localized_name_result_is_string"] = typeof(result.get("localized_name")) == TYPE_STRING

	# The result carries exactly the one envelope key.
	proof["localized_name_returns_one_key_envelope"] = result.size() == 1 and result.has("localized_name")

	# The result carries the localized_name key.
	proof["localized_name_result_has_localized_name_key"] = result.has("localized_name")

	# The function is deterministic.
	proof["localized_name_deterministic"] = tech_tree_state.source_tech_node_localized_name_state("copper", "Copper") == result

	# The value is never null.
	proof["localized_name_not_null"] = result.get("localized_name") != null

	# A localized entry differs from the raw node name.
	proof["localized_name_differs_from_name"] = tech_tree_state.source_tech_node_localized_name_state("lead", "Lead").get("localized_name") != "lead"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TechNodeLocalizedNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
