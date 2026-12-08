extends Node

const ui_state := preload("res://src/game/SourceUIState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- UI.getDependencies() (N2628):
	#     public Seq<AssetDescriptor> getDependencies(){
	#         return Seq.with(new AssetDescriptor<>(Control.class), new AssetDescriptor<>("outline", Font.class), new AssetDescriptor<>("default", Font.class), new AssetDescriptor<>(Mods.class));
	#     }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# The constant list has four descriptors.
	var result: Dictionary = ui_state.source_ui_get_dependencies_state()
	proof["get_dependencies_returns_four"] = result.get("dependencies").size() == 4

	# First is the Control class descriptor.
	proof["get_dependencies_first_is_control"] = result.get("dependencies")[0] == "Control"

	# Second is the outline font descriptor.
	proof["get_dependencies_second_is_outline_font"] = result.get("dependencies")[1] == "outline:Font"

	# Third is the default font descriptor.
	proof["get_dependencies_third_is_default_font"] = result.get("dependencies")[2] == "default:Font"

	# Fourth is the Mods class descriptor.
	proof["get_dependencies_fourth_is_mods"] = result.get("dependencies")[3] == "Mods"

	# The result carries exactly the one envelope key.
	proof["get_dependencies_returns_one_key_envelope"] = result.size() == 1 and result.has("dependencies")

	# The result carries the dependencies key.
	proof["get_dependencies_result_has_dependencies_key"] = result.has("dependencies")

	# The function is deterministic.
	proof["get_dependencies_deterministic"] = ui_state.source_ui_get_dependencies_state() == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08UIGetDependenciesProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
