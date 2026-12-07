extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SectorRect.project(float, float) (N2608):
	# SectorRect.project(float, float)
	# (Sector.java:299-302):
	#     public Vec3 project(float x, float y){
	#         float nx = (x - 0.5f) * 2f, ny = (y - 0.5f) * 2f;
	#         return result.set(center).add(right, nx).add(top, ny);
	#     }
	# A normalized [0, 1] coordinate projected into
	# 3D space as center + right * nx + top * ny.
	# Java returns an alias of the `result` temp
	# field; GD returns a fresh Vector3 value. All
	# pinned values are exactly representable in
	# binary floating point, so no epsilon is needed.

	var center := Vector3(1, 2, 3)
	var right := Vector3(1, 0, 0)
	var top := Vector3(0, 1, 0)

	# (0.5, 0.5) is the center exactly.
	proof["project_center_at_half_half"] = registry_state.source_sector_rect_project_state(0.5, 0.5, center, right, top).get("projected") == Vector3(1, 2, 3)

	# (0, 0) is center - right - top.
	proof["project_corner_zero_zero"] = registry_state.source_sector_rect_project_state(0.0, 0.0, center, right, top).get("projected") == Vector3(0, 1, 3)

	# (1, 1) is center + right + top.
	proof["project_corner_one_one"] = registry_state.source_sector_rect_project_state(1.0, 1.0, center, right, top).get("projected") == Vector3(2, 3, 3)

	# (0.75, 0.25) scales right by 0.5 and top by -0.5.
	proof["project_midpoint_scales"] = registry_state.source_sector_rect_project_state(0.75, 0.25, center, right, top).get("projected") == Vector3(1.5, 1.5, 3)

	# The result carries exactly the one envelope key.
	var result: Dictionary = registry_state.source_sector_rect_project_state(0.5, 0.5, center, right, top)
	proof["project_returns_one_key_envelope"] = result.size() == 1 and result.has("projected")

	# The value is a real Vector3.
	proof["project_returns_vector3"] = typeof(result.get("projected")) == TYPE_VECTOR3

	# The function reads no state, so repeated calls
	# agree exactly.
	var again: Dictionary = registry_state.source_sector_rect_project_state(0.5, 0.5, center, right, top)
	proof["project_deterministic"] = again == result

	# The result carries the projected key.
	proof["project_result_has_projected_key"] = result.has("projected")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorRectProjectProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
