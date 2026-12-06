extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.bullets() (N2596):
	# ContentLoader.bullets() (ContentLoader.java:320-322):
	#     public Seq<BulletType> bullets(){
	#         return getBy(ContentType.bullet);
	#     }
	# A pure delegate into source_content_loader_get_by_state
	# (N2558) with the type ordinal fixed to 3 (bullet).
	# The proof drives the function with a synthetic frame
	# (no live game state) and pins every trap. The frame
	# below is synthetic: only ordinals 0 (items, for the
	# fixed-ordinal contrast), 1 (blocks) and 3 (bullets)
	# are populated, so the pins are about order and
	# identity within the frame, not about upstream bullet
	# ids. The bullet names are real (Bullets.java:11-14:
	# placeholder, spaceLiquid, damageLightning, in id
	# order).
	# TRAP (fixed ordinal): the delegate fixes the ordinal
	# to 3 -- bullets() always returns the bullet Seq,
	# never another type's Seq. TRAP (id order): the Seq
	# is indexed by content id, so the first element is
	# the id-0 bullet and the order is the Seq order.
	# TRAP (alias): Java returns the Seq itself, not a
	# copy -- the returned Array IS the frame entry, so
	# mutating it mutates the frame. TRAP (Seq, not a
	# BulletType): bullets() returns the whole
	# Seq<BulletType>, unlike bullet(int)
	# (ContentLoader.java:324-326) which returns one
	# BulletType by id. TRAP (unchecked generic):
	# bullets() declares Seq<BulletType> but getBy
	# returns Seq<Content> -- the delegate follows
	# blocks() and does NOT cast.
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the
	# first zero constant in the file -- this proof uses
	# no float literal at all (all numbers are ints or
	# strings).
	var content_map: Array = [
		["copper", "lead"], # 0 item
		["stone-wall"], # 1 block
		[], # 2 mech_UNUSED
		["placeholder", "spaceLiquid", "damageLightning"], # 3 bullet
		["water"], # 4 liquid
		["burning"], # 5 status
		["dagger"], # 6 unit
		[], # 7 weather
		[], # 8 effect_UNUSED
		["groundZero"], # 9 sector
		[], # 10 loadout_UNUSED
		[], # 11 typeid_UNUSED
		[], # 12 error
		["serpulo", "erekir"], # 13 planet
	]

	# Ordinal 3 (bullet) returns the bullet Seq.
	proof["bullets_returns_bullets"] = (
		registry_state.source_content_loader_bullets_state(content_map)["contents"] == ["placeholder", "spaceLiquid", "damageLightning"]
	)

	# The delegate fixes the ordinal to 3: the result
	# equals getBy(3, map) and differs from getBy(0, map).
	proof["bullets_uses_fixed_bullet_ordinal"] = (
		registry_state.source_content_loader_bullets_state(content_map)["contents"] == registry_state.source_content_loader_get_by_state(3, content_map)["contents"]
		and registry_state.source_content_loader_bullets_state(content_map)["contents"] != registry_state.source_content_loader_get_by_state(0, content_map)["contents"]
	)

	# Element order is id order: the first element is
	# the id-0 bullet.
	proof["bullets_returns_first_bullet_by_id"] = (
		registry_state.source_content_loader_bullets_state(content_map)["contents"][0] == "placeholder"
	)

	# Alias: the returned Array IS the frame entry --
	# appending to it grows the frame entry itself.
	# A fresh frame is used here so the mutation does
	# not leak into the other keys' frames.
	var alias_map: Array = [[], [], [], ["placeholder"]]
	var alias_got: Array = registry_state.source_content_loader_bullets_state(alias_map)["contents"]
	alias_got.append("spaceLiquid")
	proof["bullets_returns_same_array"] = (
		alias_map[3].size() == 2
		and alias_map[3][1] == "spaceLiquid"
	)

	# Element order is preserved (id order of the
	# Seq), not sorted or reordered.
	proof["bullets_preserves_element_order"] = (
		registry_state.source_content_loader_bullets_state(content_map)["contents"][0] == "placeholder"
		and registry_state.source_content_loader_bullets_state(content_map)["contents"][1] == "spaceLiquid"
		and registry_state.source_content_loader_bullets_state(content_map)["contents"][2] == "damageLightning"
	)

	# The result is the whole Seq<BulletType>, not a
	# single BulletType.
	proof["bullets_returns_seq_not_single_bullet"] = (
		registry_state.source_content_loader_bullets_state(content_map)["contents"] is Array
		and registry_state.source_content_loader_bullets_state(content_map)["contents"].size() == 3
	)

	# An empty bullet Seq is a live (empty) Seq, never
	# null.
	var empty_map: Array = [[], [], [], [], [], [], [], [], [], [], [], [], [], []]
	proof["bullets_returns_empty_seq_when_no_bullets"] = (
		registry_state.source_content_loader_bullets_state(empty_map)["contents"] == []
		and registry_state.source_content_loader_bullets_state(empty_map)["contents"].size() == 0
	)

	# The result is the one-key envelope
	# {"contents": Array}.
	var envelope: Dictionary = registry_state.source_content_loader_bullets_state(content_map)
	proof["bullets_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("contents")
		and envelope["contents"] is Array
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderBulletsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
