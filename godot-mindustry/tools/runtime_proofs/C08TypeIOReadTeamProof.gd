extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readTeam(Reads) (N2611):
	# TypeIO.java:1016-1017:
	# public static Team readTeam(Reads read){
	# return Team.get(read.b());
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_team_state(3)
	proof["team_is_read_id"] = result.get("team") == 3
	proof["team_is_int"] = typeof(result.get("team")) == TYPE_INT
	var zero: Dictionary = state.source_type_io_read_team_state(0)
	proof["team_zero_is_valid"] = zero.get("team") == 0
	proof["team_returns_one_key_envelope"] = result.size() == 1 and result.has("team")
	proof["team_result_has_team_key"] = result.has("team")
	var again: Dictionary = state.source_type_io_read_team_state(3)
	proof["team_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_team_state(3)
	proof["team_stateless_across_calls"] = third == result
	proof["team_not_null"] = result.get("team") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadTeamProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
