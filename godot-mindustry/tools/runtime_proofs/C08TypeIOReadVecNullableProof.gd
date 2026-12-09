extends Node

const state := preload("res://src/game/SourceTypeIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- TypeIO.readVecNullable(Reads) (N2653):
	# TypeIO.java:894-897:
	# public static @Nullable Vec2 readVecNullable(Reads read){
	# float x = read.f(), y = read.f();
	# return Float.isNaN(x) || Float.isNaN(y) ? null : new Vec2(x, y);
	# }
	# Frame: the GD function receives the
	# two already-read floats and returns
	# {"vec": null} when either is NaN, else
	# {"vec": {"x", "y"}} -- the same dict
	# shape readVec2 returns, carried under
	# the "vec" key. (The draft says "Vec3
	# + flag byte"; the pinned upstream body
	# is a Vec2 with a NaN sentinel on two
	# floats.)

	var result: Dictionary = state.source_type_io_read_vec_nullable_state(1.5, 2.5)
	proof["vec_nullable_value_is_dict"] = result.get("vec") is Dictionary and result.get("vec").get("x") == 1.5 and result.get("vec").get("y") == 2.5
	proof["vec_nullable_nan_x_is_null"] = state.source_type_io_read_vec_nullable_state(NAN, 2.5).get("vec") == null
	proof["vec_nullable_nan_y_is_null"] = state.source_type_io_read_vec_nullable_state(1.5, NAN).get("vec") == null
	proof["vec_nullable_nan_both_is_null"] = state.source_type_io_read_vec_nullable_state(NAN, NAN).get("vec") == null
	proof["vec_nullable_returns_null_or_dict"] = state.source_type_io_read_vec_nullable_state(0.0, 0.0).get("vec") is Dictionary and state.source_type_io_read_vec_nullable_state(NAN, 0.0).get("vec") == null
	var again: Dictionary = state.source_type_io_read_vec_nullable_state(1.5, 2.5)
	proof["vec_nullable_deterministic"] = again == result
	var third: Dictionary = state.source_type_io_read_vec_nullable_state(1.5, 2.5)
	proof["vec_nullable_stateless_across_calls"] = third == result
	proof["vec_nullable_zero_is_dict"] = state.source_type_io_read_vec_nullable_state(0.0, 0.0).get("vec") == {"x": 0.0, "y": 0.0}

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08TypeIOReadVecNullableProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
