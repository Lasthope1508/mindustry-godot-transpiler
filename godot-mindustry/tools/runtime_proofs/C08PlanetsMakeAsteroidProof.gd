extends Node

const content_registry := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

# --- Planets.makeAsteroid() (N2648):
# Planets.makeAsteroid(String, Planet, Block, Block, int, float, int, float, Cons)
# (core/src/mindustry/content/Planets.java:172-210).
# Frame: the config fields are computed from the precomputed
# inputs (radius literal 0.12f, camRadius 0.68f * scale);
# the cgen callback effect arrives as the precomputed
# generator_config dict; meshLoader is recorded as a
# descriptor only -- no mesh is built in GD.
# TRAP (Color ==): whole Colors compare exactly (both sides
# round to float32 identically); never compare a Color
# component against a float literal -- float32 0.4 is not
# float64 0.4. TRAP (camRadius): 0.68 * 2.0 is not
# exactly 1.36 in float64 -- use is_equal_approx.

	var gier: Dictionary = content_registry.source_planets_make_asteroid_state("gier", "erekir", "ferricStoneWall", "carbonWall", -5, 0.4, 7, 1.0, Color(0.4, 0.3, 0.2, 0.5), Color(0.6, 0.5, 0.4, 1.0), {"min": 25, "max": 35, "carbon_chance": 0.6, "ice_chance": 0.0, "beryl_chance": 0.1}).get("planet")
	var gier_scaled: Dictionary = content_registry.source_planets_make_asteroid_state("gier", "erekir", "ferricStoneWall", "carbonWall", -5, 0.4, 7, 2.0, Color(0.4, 0.3, 0.2, 0.5), Color(0.6, 0.5, 0.4, 1.0), {}).get("planet")
	proof['planets_make_asteroid_config'] = gier.get("name") == "gier" and gier.get("parent") == "erekir" and gier.get("radius") == 0.12 and gier.get("has_atmosphere") == false and gier.get("update_lighting") == false and gier.get("sectors").size() == 1 and gier.get("sectors")[0].get("ptile") == "empty" and gier.get("cam_radius") == 0.68 and is_equal_approx(gier_scaled.get("cam_radius"), 1.36) and gier.get("min_zoom") == 0.6 and gier.get("draw_orbit") == false and gier.get("accessible") == false and gier.get("clip_radius") == 2.0 and gier.get("default_env") == "space" and gier.get("icon") == "commandRally"
	proof['planets_make_asteroid_generator_config'] = gier.get("generator").get("kind") == "asteroid" and gier.get("generator").get("config") == {"min": 25, "max": 35, "carbon_chance": 0.6, "ice_chance": 0.0, "beryl_chance": 0.1}
	proof['planets_make_asteroid_mesh_count'] = gier.get("mesh_loader").get("mesh_count") == 8 and content_registry.source_planets_make_asteroid_state("x", "sun", "stoneWall", "iceWall", -1, 0.5, 0, 1.0, Color.WHITE, Color.WHITE, {}).get("planet").get("mesh_loader").get("mesh_count") == 1 and content_registry.source_planets_make_asteroid_state("x", "sun", "stoneWall", "iceWall", -1, 0.5, -1, 1.0, Color.WHITE, Color.WHITE, {}).get("planet").get("mesh_loader").get("mesh_count") == 1
	var first: Dictionary = gier.get("mesh_loader").get("first_mesh")
	proof['planets_make_asteroid_first_mesh'] = first.get("seed") == -5 and first.get("divisions") == 2 and first.get("radius") == 0.12 and first.get("octaves") == 2 and first.get("persistence") == 0.55 and first.get("scale") == 0.45 and first.get("mag") == 14.0 and first.get("color1") == Color(0.6, 0.5, 0.4, 1.0) and first.get("color2") == Color(0.4, 0.3, 0.2, 0.5) and first.get("coct") == 3 and first.get("cper") == 0.6 and first.get("cscl") == 0.38 and first.get("cthresh") == 0.4
	var piece: Dictionary = gier.get("mesh_loader").get("piece_mesh")
	proof['planets_make_asteroid_piece_mesh'] = piece.get("seed_offset") == 1 and piece.get("divisions") == 1 and piece.get("radius_base") == 0.022 and piece.get("radius_random") == 0.039 and piece.get("octaves") == 2 and piece.get("persistence") == 0.6 and piece.get("scale") == 0.38 and piece.get("mag") == 20.0 and piece.get("color1") == Color(0.6, 0.5, 0.4, 1.0) and piece.get("color2") == Color(0.4, 0.3, 0.2, 0.5) and piece.get("coct") == 3 and piece.get("cper") == 0.6 and piece.get("cscl") == 0.38 and piece.get("cthresh") == 0.4 and piece.get("translation_length_min") == 0.44 and piece.get("translation_length_max") == 1.4
	var tinted: Color = gier.get("mesh_loader").get("tinted")
	proof['planets_make_asteroid_tinted'] = tinted == Color(0.4, 0.3, 0.2, 0.5) and gier.get("mesh_loader").get("icon_color") == Color(0.4, 0.3, 0.2, 0.5) and gier.get("mesh_loader").get("base_color") == Color(0.6, 0.5, 0.4, 1.0) and is_equal_approx(content_registry.source_planets_make_asteroid_state("x", "sun", "stoneWall", "iceWall", -1, 0.5, 1, 1.0, Color(1.0, 0.0, 0.0, 0.8), Color.WHITE, {}).get("planet").get("mesh_loader").get("tinted").a, 0.2)
	var result: Dictionary = content_registry.source_planets_make_asteroid_state("gier", "erekir", "ferricStoneWall", "carbonWall", -5, 0.4, 7, 1.0, Color(0.4, 0.3, 0.2, 0.5), Color(0.6, 0.5, 0.4, 1.0), {"min": 25})
	proof['planets_make_asteroid_returns_dict'] = typeof(result) == TYPE_DICTIONARY and result.has("planet") and result.size() == 1 and result.get("planet").size() == 15
	proof['planets_make_asteroid_idempotent'] = content_registry.source_planets_make_asteroid_state("gier", "erekir", "ferricStoneWall", "carbonWall", -5, 0.4, 7, 1.0, Color(0.4, 0.3, 0.2, 0.5), Color(0.6, 0.5, 0.4, 1.0), {"min": 25}) == content_registry.source_planets_make_asteroid_state("gier", "erekir", "ferricStoneWall", "carbonWall", -5, 0.4, 7, 1.0, Color(0.4, 0.3, 0.2, 0.5), Color(0.6, 0.5, 0.4, 1.0), {"min": 25})

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PlanetsMakeAsteroidProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
