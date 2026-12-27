extends Node

const state := preload("res://src/game/SourceWeaponsCoreState.gd")


func _run(over: Dictionary) -> Dictionary:
	var d := {"weapon": "weapon", "clone_result": "clone", "clone_throws_clone_not_supported": false, "clone_throws_other": null}
	d.merge(over, true)
	return state.source_weapon_copy_state(d["weapon"], d["clone_result"], d["clone_throws_clone_not_supported"], d["clone_throws_other"])


func _ready() -> void:
	var proof: Dictionary = {}
	var r := _run({})
	proof["returns_clone_verbatim"] = r.get("result") == "clone" and r.get("thrown_error") == null
	proof["null_clone_returns_null"] = _run({"clone_result": null}).get("result") == null and _run({"clone_result": null}).get("thrown_error") == null
	proof["shallow_shared_fields"] = r.get("shallow_shared_fields") == ["bullet", "shoot", "parts"]
	var wrapped := _run({"clone_throws_clone_not_supported": true})
	proof["clone_not_supported_wrapped"] = wrapped.get("thrown_error") == "RuntimeException" and wrapped.get("thrown_message") == "very good language design" and wrapped.get("thrown_cause") == "CloneNotSupportedException" and wrapped.get("result") == null
	var other := _run({"clone_throws_other": "IllegalStateException"})
	proof["other_throw_propagates_verbatim"] = other.get("thrown_error") == "IllegalStateException" and other.get("thrown_message") == null and other.get("thrown_cause") == null
	proof["clean_flags_on_success"] = r.get("thrown_error") == null and r.get("thrown_message") == null and r.get("thrown_cause") == null and r.get("thrown_stage") == null
	proof["result_is_clone_not_original"] = r.get("result") != "weapon"
	proof["cause_only_on_wrap"] = r.get("thrown_cause") == null and other.get("thrown_cause") == null and wrapped.get("thrown_cause") == "CloneNotSupportedException"
	proof["matches"] = proof.values().all(func(v): return v == true)
	print("C_08_WEAPON_COPY_PROOF " + JSON.stringify(proof))
	get_tree().quit()
