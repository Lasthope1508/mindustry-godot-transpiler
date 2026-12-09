extends Node

const file_tree_state := preload("res://src/game/SourceFileTreeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- FileTree.resolve(String) (N2628):
	#     public Fi resolve(String fileName){
	#         return get(fileName);
	#     }

	# TRAP: the frame carries precomputed values only -- no live object is read.

	# A resolved path passes through.
	proof["file_tree_resolve_returns_path"] = file_tree_state.source_file_tree_resolve_state("saves/save0.msav").get("file") == "saves/save0.msav"

	# Nothing found returns null.
	proof["file_tree_resolve_returns_null"] = file_tree_state.source_file_tree_resolve_state(null).get("file") == null

	# The result carries exactly the one envelope key.
	var result: Dictionary = file_tree_state.source_file_tree_resolve_state("saves/save0.msav")
	proof["file_tree_resolve_returns_one_key_envelope"] = result.size() == 1 and result.has("file")

	# The result carries the file key.
	proof["file_tree_resolve_result_has_file_key"] = result.has("file")

	# A found path is a real String.
	proof["file_tree_resolve_path_is_string"] = typeof(result.get("file")) == TYPE_STRING

	# The absent branch is really null (TYPE_NIL).
	var absent: Dictionary = file_tree_state.source_file_tree_resolve_state(null)
	proof["file_tree_resolve_null_is_nil"] = typeof(absent.get("file")) == TYPE_NIL

	# The function is deterministic.
	proof["file_tree_resolve_deterministic"] = file_tree_state.source_file_tree_resolve_state("saves/save0.msav") == result

	# A further call agrees as well -- the function keeps no state between calls.
	var third: Dictionary = file_tree_state.source_file_tree_resolve_state("saves/save0.msav")
	proof["file_tree_resolve_stateless_across_calls"] = third == result

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08FileTreeResolveProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
