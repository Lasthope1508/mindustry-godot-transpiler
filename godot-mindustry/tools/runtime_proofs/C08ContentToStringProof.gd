extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Content.toString() (N2607):
	# Content.toString() (Content.java:74-76):
	#     public String toString(){
	#         return getContentType().name() + "#" + id;
	#     }
	# The base-class toString of the Content
	# hierarchy: the enum name is the BARE constant
	# name (Enum.name() never carries the
	# ContentType. prefix) and the short id prints
	# as a plain int (Java promotes short to int;
	# GD int is 64-bit, no wrap). TRAP (Godot
	# 4.6.2, the N2492 lesson): float zero
	# constants in one script all take the sign of
	# the first zero constant in the file -- this
	# proof uses no float literal at all (all
	# numbers are ints or strings).
	proof["content_to_string_item"] = (
		registry_state.source_content_to_string_state("item", 5)["to_string"] == "item#5"
	)
	proof["content_to_string_block_zero"] = (
		registry_state.source_content_to_string_state("block", 0)["to_string"] == "block#0"
	)
	proof["content_to_string_no_prefix"] = (
		not registry_state.source_content_to_string_state("item", 5)["to_string"].begins_with("ContentType.")
		and registry_state.source_content_to_string_state("liquid", 3)["to_string"] == "liquid#3"
	)
	proof["content_to_string_hash_separator"] = (
		registry_state.source_content_to_string_state("unit", 12)["to_string"] == "unit#12"
		and "#" in registry_state.source_content_to_string_state("unit", 12)["to_string"]
	)
	proof["content_to_string_large_id"] = (
		registry_state.source_content_to_string_state("unit", 123)["to_string"] == "unit#123"
	)

	# The result is the one-key envelope
	# {"to_string": String}.
	var envelope: Dictionary = registry_state.source_content_to_string_state("item", 5)
	proof["content_to_string_returns_one_key_envelope"] = (
		envelope.size() == 1
		and envelope.has("to_string")
		and envelope["to_string"] == "item#5"
	)
	proof["content_to_string_value_is_string"] = (
		typeof(registry_state.source_content_to_string_state("item", 5)["to_string"]) == TYPE_STRING
	)
	proof["content_to_string_weather"] = (
		registry_state.source_content_to_string_state("weather", 2)["to_string"] == "weather#2"
	)

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08ContentToStringProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
