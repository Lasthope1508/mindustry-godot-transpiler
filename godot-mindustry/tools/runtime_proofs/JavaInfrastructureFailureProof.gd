# Protocol witness only. This does not implement generated caller lowering,
# source catch/finally, cohort admission, or an additional Mindustry method.
extends SceneTree

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")

class CallerWitness:
	extends RefCounted
	var events: Array = []
	var result: Variant
	var middle_result: Variant
	var throwable := RefCounted.new()

	func left_getter(mode: String) -> Variant:
		events.append("left_before")
		if mode == "refuse":
			result = Failure.new("unregistered_receiver", "mindustry.logic.LVar.obj()")
		elif mode == "throw":
			result = Completion.throwing(throwable)
		else:
			result = Completion.normal_value(null)
		return result

	func middle(mode: String) -> Variant:
		events.append("middle_before")
		middle_result = left_getter(mode)
		if middle_result is Failure:
			return middle_result
		if middle_result.kind == Completion.Kind.THROW:
			return middle_result
		events.append("right_getter")
		return middle_result

	func outer(mode: String) -> Variant:
		events.append("outer_before")
		var completion = middle(mode)
		if completion is Failure:
			return completion
		# Deliberately models the boundary of a participating source catch.
		# It is a witness, not a general Java catch implementation.
		if completion.kind == Completion.Kind.THROW:
			events.append("source_catch")
			return completion
		events.append("outer_after")
		return completion


func _initialize() -> void:
	var matches := {}
	var refused := CallerWitness.new()
	var refusal = refused.outer("refuse")
	matches["exact_carrier"] = refusal.get_script() == Failure
	matches["diagnostic_fields"] = refusal.reason == "unregistered_receiver" and refusal.source_descriptor == "mindustry.logic.LVar.obj()"
	matches["not_completion"] = not (refusal is Completion)
	matches["three_completion_kinds"] = Completion.Kind.keys() == ["NORMAL_VALUE", "NORMAL_VOID", "THROW"]
	var defaults_distinct := true
	for value in [null, false, 0, 0.0]:
		var normal: Variant = Completion.normal_value(value)
		defaults_distinct = defaults_distinct and not (normal is Failure) and normal.kind == Completion.Kind.NORMAL_VALUE
	var void_result: Variant = Completion.normal_void()
	var throw_result: Variant = Completion.throwing(RefCounted.new())
	matches["normal_defaults_distinct"] = defaults_distinct and not (void_result is Failure)
	matches["source_throw_distinct"] = not (throw_result is Failure)
	matches["same_refusal_two_frames"] = is_same(refusal, refused.result) and is_same(refusal, refused.middle_result)
	matches["right_getter_suppressed"] = not refused.events.has("right_getter")
	matches["trailing_effects_suppressed"] = not refused.events.has("outer_after")
	matches["source_catch_suppressed"] = not refused.events.has("source_catch")
	matches["prior_effects_preserved"] = refused.events == ["outer_before", "middle_before", "left_before"]
	var normal := CallerWitness.new()
	var normal_result = normal.outer("normal")
	matches["normal_path_continues"] = normal_result.kind == Completion.Kind.NORMAL_VALUE and normal_result.payload == null and normal.events == ["outer_before", "middle_before", "left_before", "right_getter", "outer_after"]
	var abrupt := CallerWitness.new()
	var thrown = abrupt.outer("throw")
	matches["source_throw_same_identity"] = is_same(thrown, abrupt.result) and is_same(thrown.payload, abrupt.throwable)
	matches["source_throw_uses_source_catch"] = abrupt.events == ["outer_before", "middle_before", "left_before", "source_catch"]
	var independent := CallerWitness.new()
	matches["independent_refusals"] = not is_same(refusal, independent.outer("refuse"))
	var version := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [version.major, version.minor, version.patch, version.status, version.build, str(version.hash).left(9)]
	print("JAVA_INFRASTRUCTURE_FAILURE " + JSON.stringify({"version": build, "matches": matches}))
	quit(0 if matches.values().all(func(value): return value == true) else 1)
