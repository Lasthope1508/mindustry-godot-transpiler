extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- ContentLoader.statusEffects() (N2569):
	# ContentLoader.statusEffects() (ContentLoader.java:328-330):
	#     public Seq<StatusEffect> statusEffects(){
	#         return getBy(ContentType.status);
	#     }
	# A pure delegate into source_content_loader_get_by_state
	# (N2558) with the type ordinal fixed to 5 (status).
	# The proof drives the function with a synthetic frame
	# (no live game state) and pins every trap. The frame
	# below is synthetic: only ordinals 0 (items, unused
	# here), 5 (status effects) and 6 (units, for the
	# fixed-ordinal contrast) are populated, so the pins
	# are about order and identity within the frame, not
	# about upstream status-effect ids. The status names
	# are real (StatusEffects.java: burning, freezing,
	# wet -- declared in loadAll order).
	# TRAP (fixed ordinal): the delegate fixes the ordinal
	# to 5 -- statusEffects() always returns the status
	# Seq, never another type's Seq. TRAP (id order): the
	# Seq is indexed by content id, so the first element
	# is the id-0 status effect and the order is the Seq
	# order. TRAP (alias): Java returns the Seq itself,
	# not a copy -- the returned Array IS the frame entry,
	# so mutating it mutates the frame. TRAP (Seq, not a
	# StatusEffect): statusEffects() returns the whole
	# Seq<StatusEffect>, unlike statusEffect(String)
	# (N2567) which returns one StatusEffect.
	# TRAP (Godot 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of the
	# first zero constant in the file -- this proof uses
	# no float literal at all (all numbers are ints or
	# strings).
	var content_map: Array = [
		["copper", "lead"], # 0 item
		[], # 1 block
		[], # 2 mech_UNUSED
		[], # 3 bullet
		["water"], # 4 liquid
		["burning", "freezing", "wet"], # 5 status
		["dagger"], # 6 unit
	]

	# Ordinal 5 (status) returns the status-effect Seq.
	proof["status_effects_returns_status_effects"] = (
		registry_state.source_content_loader_status_effects_state(content_map)["contents"] == ["burning", "freezing", "wet"]
	)

	# The delegate fixes the ordinal to 5: the result
	# equals getBy(5, map) and differs from getBy(6, map).
	proof["status_effects_uses_fixed_status_ordinal"] = (
		registry_state.source_content_loader_status_effects_state(content_map)["contents"] == registry_state.source_content_loader_get_by_state(5, content_map)["contents"]
		and registry_state.source_content_loader_status_effects_state(content_map)["contents"] != registry_state.source_content_loader_get_by_state(6, content_map)["contents"]
	)

	# Element order is id order: the first element is
	# the id-0 status effect.
	proof["status_effects_returns_first_status_effect_by_id"] = (
		registry_state.source_content_loader_status_effects_state(content_map)["contents"][0] == "burning"
	)

	# Alias: the returned Array IS the frame entry --
	# appending to it grows the frame entry itself.
	# A fresh frame is used here so the mutation does
	# not leak into the other keys' frames.
	var alias_map: Array = [[], [], [], [], [], ["burning"], []]
	var alias_got: Array = registry_state.source_content_loader_status_effects_state(alias_map)["contents"]
	alias_got.append("freezing")
	proof["status_effects_returns_same_array"] = (
		alias_map[5].size() == 2
		and alias_map[5][1] == "freezing"
	)

	# Element order is preserved (id order of the
	# Seq), not sorted or reordered.
	proof["status_effects_preserves_element_order"] = (
		registry_state.source_content_loader_status_effects_state(content_map)["contents"][0] == "burning"
		and registry_state.source_content_loader_status_effects_state(content_map)["contents"][1] == "freezing"
		and registry_state.source_content_loader_status_effects_state(content_map)["contents"][2] == "wet"
	)

	# The result is the whole Seq<StatusEffect>, not a
	# single StatusEffect.
	proof["status_effects_returns_seq_not_single_effect"] = (
		registry_state.source_content_loader_status_effects_state(content_map)["contents"] is Array
		and registry_state.source_content_loader_status_effects_state(content_map)["contents"].size() == 3
	)

	# An empty status Seq is a live (empty) Seq, never
	# null.
	var empty_map: Array = [[], [], [], [], [], [], []]
	proof["status_effects_returns_empty_seq_when_no_effects"] = (
		registry_state.source_content_loader_status_effects_state(empty_map)["contents"] == []
		and registry_state.source_content_loader_status_effects_state(empty_map)["contents"].size() == 0
	)

	# The result is the one-key envelope
	# {"contents": Array}.
	var envelope: Dictionary = registry_state.source_content_loader_status_effects_state(content_map)
	proof["status_effects_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("contents")
		and envelope["contents"] is Array
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentLoaderStatusEffectsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
