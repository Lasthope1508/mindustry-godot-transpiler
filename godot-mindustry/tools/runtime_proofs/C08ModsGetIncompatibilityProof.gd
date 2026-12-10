extends Node

const state := preload("res://src/game/SourceModsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Mods.getIncompatibility(Seq) (N2659):
	# Mods.java:1007-1016:
	# public Seq<String> getIncompatibility(Seq<String> out){
	# Seq<String> mods = getModStrings();
	# Seq<String> result = mods.copy();
	# for(String mod : mods){
	# if(out.remove(mod)){
	# result.remove(mod);
	# }
	# }
	# return result;
	# }
	# Frame: getModStrings() arrives precomputed
	# as `mods`; `out` arrives as a copy of the
	# caller's Seq (Java mutates its out arg).

	var mods: Array = ["a:1.0", "b:2.0", "c:3.0"]
	var result: Dictionary = state.source_mods_get_incompatibility_state(mods, ["b:2.0"])
	proof["incompatibility_removes_out_mods"] = result.get("incompatible") == ["a:1.0", "c:3.0"]
	proof["incompatibility_keeps_other_mods"] = result.get("incompatible").has("a:1.0") and result.get("incompatible").has("c:3.0")
	proof["incompatibility_empty_out_keeps_all"] = state.source_mods_get_incompatibility_state(mods, []).get("incompatible") == ["a:1.0", "b:2.0", "c:3.0"]
	proof["incompatibility_all_in_out_gives_empty"] = state.source_mods_get_incompatibility_state(mods, ["a:1.0", "b:2.0", "c:3.0"]).get("incompatible") == []
	proof["incompatibility_duplicate_mod_in_out"] = state.source_mods_get_incompatibility_state(["a:1.0", "b:2.0"], ["b:2.0", "b:2.0"]).get("incompatible") == ["a:1.0"]
	var out: Array = ["b:2.0"]
	var first: Dictionary = state.source_mods_get_incompatibility_state(mods, out)
	var second: Dictionary = state.source_mods_get_incompatibility_state(mods, out)
	proof["incompatibility_out_copy_not_mutated"] = first == second and out == ["b:2.0"]
	proof["incompatibility_returns_one_key_envelope"] = result.size() == 1 and result.has("incompatible")
	proof["incompatibility_deterministic"] = second == first

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ModsGetIncompatibilityProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
