extends Node

const net_state := preload("res://src/game/SourceNetState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- BeControl.active() (N2630):
# BeControl.active() (core/src/mindustry/net/BeControl.java):
#     public boolean active(){
#         return Version.type.equals("bleeding-edge") && !steam;
# True only for a bleeding-edge build that is not on Steam.

	proof["be_control_active_bleeding_edge_no_steam"] = net_state.source_be_control_active_state("bleeding-edge", false).get("active") == true
	proof["be_control_active_bleeding_edge_with_steam"] = net_state.source_be_control_active_state("bleeding-edge", true).get("active") == false
	proof["be_control_active_stable_no_steam"] = net_state.source_be_control_active_state("official", false).get("active") == false
	proof["be_control_active_empty_version"] = net_state.source_be_control_active_state("", false).get("active") == false
	proof["be_control_active_case_sensitive"] = net_state.source_be_control_active_state("Bleeding-Edge", false).get("active") == false
	var result: Dictionary = net_state.source_be_control_active_state("bleeding-edge", false)
	proof["be_control_active_returns_bool"] = typeof(result.get("active")) == TYPE_BOOL
	proof["be_control_active_result_has_key"] = result.has("active")
	proof["be_control_active_result_size_one"] = result.size() == 1

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08BeControlActiveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
