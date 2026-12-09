extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readBulletType(Reads) (N2611):
	# TypeIO.java:1096-1097:
	# public static BulletType readBulletType(Reads read){
	# return content.getByID(ContentType.bullet, read.s());
	# Frame: the GD function receives the values
	# the Java Reads stream would have produced,
	# already read -- there is no stream in GD.

	var result: Dictionary = state.source_type_io_read_bullet_type_state(9)
	proof["bullet_type_is_read_id"] = result.get("bullet_type") == 9
	proof["bullet_type_is_int"] = typeof(result.get("bullet_type")) == TYPE_INT
	var zero: Dictionary = state.source_type_io_read_bullet_type_state(0)
	proof["bullet_type_zero_is_valid"] = zero.get("bullet_type") == 0
	proof["bullet_type_returns_one_key_envelope"] = result.size() == 1 and result.has("bullet_type")
	proof["bullet_type_result_has_bullet_type_key"] = result.has("bullet_type")
	var again: Dictionary = state.source_type_io_read_bullet_type_state(9)
	proof["bullet_type_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_bullet_type_state(9)
	proof["bullet_type_stateless_across_calls"] = third == result
	proof["bullet_type_not_null"] = result.get("bullet_type") != null

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadBulletTypeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
