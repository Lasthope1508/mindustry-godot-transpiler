extends Node

const save_file_reader_state := preload("res://src/game/SourceSaveFileReaderState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SaveFileReader.mapFallback(String) (N2561):
	# SaveFileReader.mapFallback(String) (SaveFileReader.java:83-85):
	#     public static String mapFallback(String name){
	#         return fallback.get(name, name);
	#     }
	# A single pure static lookup on the frame:
	# fallback is the static constant at
	# SaveFileReader.java:11 (`public static final
	# ObjectMap<String, String> fallback =
	# ObjectMap.of(...)`, the legacy unit-factory /
	# mech-pad renames), passed in here as a
	# precomputed Dictionary; a name absent from
	# the table keeps its own name (the default IS
	# the name). The proof drives the function with
	# the full constant table copied verbatim from
	# SaveFileReader.java:11-68 and pins every trap.
	# TRAP (default is the name): `get(name, name)`
	# -- an unknown name comes back unchanged,
	# never null, and there is no second fallback.
	# TRAP (wrong table): this table is NOT
	# SaveVersion.modContentNameMap (SaveFileReader.
	# java:70, the block renames getByName uses in
	# N2554) -- the two tables overlap on a few
	# block names ("water" -> "shallow-water") but
	# are different constants. TRAP (null name):
	# Java `fallback.get(null, null)` returns null
	# per ObjectMap semantics -- the proof does NOT
	# drive a null through the GD function; the
	# limit is recorded in the N2561 deferred_exprs.
	# TRAP (Godot 4.6.2, the N2492 lesson): float
	# zero constants in one script all take the sign
	# of the first zero constant in the file -- this
	# proof uses no float literal at all (all values
	# are strings).
	var fallback: Dictionary = {
		"dart-mech-pad": "legacy-mech-pad",
		"dart-ship-pad": "legacy-mech-pad",
		"javelin-ship-pad": "legacy-mech-pad",
		"trident-ship-pad": "legacy-mech-pad",
		"glaive-ship-pad": "legacy-mech-pad",
		"alpha-mech-pad": "legacy-mech-pad",
		"tau-mech-pad": "legacy-mech-pad",
		"omega-mech-pad": "legacy-mech-pad",
		"delta-mech-pad": "legacy-mech-pad",
		"draug-factory": "legacy-unit-factory",
		"spirit-factory": "legacy-unit-factory",
		"phantom-factory": "legacy-unit-factory",
		"wraith-factory": "legacy-unit-factory",
		"ghoul-factory": "legacy-unit-factory-air",
		"revenant-factory": "legacy-unit-factory-air",
		"dagger-factory": "legacy-unit-factory",
		"crawler-factory": "legacy-unit-factory",
		"titan-factory": "legacy-unit-factory-ground",
		"fortress-factory": "legacy-unit-factory-ground",
		"mass-conveyor": "payload-conveyor",
		"vestige": "scepter",
		"turbine-generator": "steam-generator",
		"rocks": "stone-wall",
		"sporerocks": "spore-wall",
		"icerocks": "ice-wall",
		"dunerocks": "dune-wall",
		"sandrocks": "sand-wall",
		"shalerocks": "shale-wall",
		"snowrocks": "snow-wall",
		"saltrocks": "salt-wall",
		"dirtwall": "dirt-wall",
		"ignarock": "basalt",
		"holostone": "dacite",
		"holostone-wall": "dacite-wall",
		"rock": "boulder",
		"snowrock": "snow-boulder",
		"cliffs": "stone-wall",
		"craters": "crater-stone",
		"deepwater": "deep-water",
		"water": "shallow-water",
		"sand": "sand-floor",
		"slag": "molten-slag",
		"cryofluidmixer": "cryofluid-mixer",
		"block-forge": "constructor",
		"block-unloader": "payload-unloader",
		"block-loader": "payload-loader",
		"thermal-pump": "impulse-pump",
		"alloy-smelter": "surge-smelter",
		"steam-vent": "rhyolite-vent",
		"fabricator": "tank-fabricator",
		"basic-reconstructor": "refabricator",
	}

	# Legacy mech-pad names map to the single
	# legacy pad (every *-mech-pad / *-ship-pad
	# entry in the table).
	proof["map_fallback_returns_legacy_mech_pad"] = (
		save_file_reader_state.source_save_file_reader_map_fallback_state("dart-mech-pad", fallback)["name"] == "legacy-mech-pad"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("dart-ship-pad", fallback)["name"] == "legacy-mech-pad"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("javelin-ship-pad", fallback)["name"] == "legacy-mech-pad"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("trident-ship-pad", fallback)["name"] == "legacy-mech-pad"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("glaive-ship-pad", fallback)["name"] == "legacy-mech-pad"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("alpha-mech-pad", fallback)["name"] == "legacy-mech-pad"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("tau-mech-pad", fallback)["name"] == "legacy-mech-pad"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("omega-mech-pad", fallback)["name"] == "legacy-mech-pad"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("delta-mech-pad", fallback)["name"] == "legacy-mech-pad"
	)

	# Legacy ground unit factories map to the
	# legacy unit factory.
	proof["map_fallback_returns_legacy_unit_factory"] = (
		save_file_reader_state.source_save_file_reader_map_fallback_state("draug-factory", fallback)["name"] == "legacy-unit-factory"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("spirit-factory", fallback)["name"] == "legacy-unit-factory"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("phantom-factory", fallback)["name"] == "legacy-unit-factory"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("wraith-factory", fallback)["name"] == "legacy-unit-factory"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("dagger-factory", fallback)["name"] == "legacy-unit-factory"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("crawler-factory", fallback)["name"] == "legacy-unit-factory"
	)

	# Legacy air unit factories map to the legacy
	# air unit factory (a different target from
	# the ground factories above).
	proof["map_fallback_returns_legacy_unit_factory_air"] = (
		save_file_reader_state.source_save_file_reader_map_fallback_state("ghoul-factory", fallback)["name"] == "legacy-unit-factory-air"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("revenant-factory", fallback)["name"] == "legacy-unit-factory-air"
	)

	# Legacy block renames from the same table
	# (rocks/walls/floors) -- including "water",
	# which also appears in modContentNameMap but
	# is mapped here by THIS table.
	proof["map_fallback_returns_legacy_block_rename"] = (
		save_file_reader_state.source_save_file_reader_map_fallback_state("rocks", fallback)["name"] == "stone-wall"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("sporerocks", fallback)["name"] == "spore-wall"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("dirtwall", fallback)["name"] == "dirt-wall"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("water", fallback)["name"] == "shallow-water"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("slag", fallback)["name"] == "molten-slag"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("rock", fallback)["name"] == "boulder"
	)

	# Legacy conveyor / loader / smelter renames
	# from the same table.
	proof["map_fallback_returns_payload_conveyor"] = (
		save_file_reader_state.source_save_file_reader_map_fallback_state("mass-conveyor", fallback)["name"] == "payload-conveyor"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("block-forge", fallback)["name"] == "constructor"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("block-unloader", fallback)["name"] == "payload-unloader"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("block-loader", fallback)["name"] == "payload-loader"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("alloy-smelter", fallback)["name"] == "surge-smelter"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("fabricator", fallback)["name"] == "tank-fabricator"
	)

	# A name absent from the table keeps its own
	# name -- never null, no second fallback.
	proof["map_fallback_keeps_unknown_name"] = (
		save_file_reader_state.source_save_file_reader_map_fallback_state("copper-wall", fallback)["name"] == "copper-wall"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("dagger", fallback)["name"] == "dagger"
		and save_file_reader_state.source_save_file_reader_map_fallback_state("steam-generator", fallback)["name"] == "steam-generator"
	)

	# The empty name is absent from the table, so
	# it keeps itself.
	proof["map_fallback_keeps_empty_name"] = (
		save_file_reader_state.source_save_file_reader_map_fallback_state("", fallback)["name"] == ""
	)

	# The result is the one-key envelope {"name":
	# String} -- for mapped and unmapped names
	# alike.
	var envelope: Dictionary = save_file_reader_state.source_save_file_reader_map_fallback_state("draug-factory", fallback)
	var plain_envelope: Dictionary = save_file_reader_state.source_save_file_reader_map_fallback_state("copper-wall", fallback)
	proof["map_fallback_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("name")
		and envelope["name"] is String
		and envelope["name"] == "legacy-unit-factory"
		and plain_envelope.size() == 1
		and plain_envelope.has("name")
		and plain_envelope["name"] is String
		and plain_envelope["name"] == "copper-wall"
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SaveFileReaderMapFallbackProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
