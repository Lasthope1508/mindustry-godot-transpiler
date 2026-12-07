# Explicitly a compatibility fixture, not a generated Mindustry source method.
extends SceneTree

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const References = preload("res://src/runtime/JavaReferenceOperations.gd")
const Identity = preload("res://src/runtime/JavaExceptionIdentity.gd")

class Holder:
	extends RefCounted
	var value: int = 7

class FakeException:
	extends RefCounted
	const JAVA_NAME = "java.lang.NullPointerException"

class SelectedGraph:
	extends RefCounted
	var events: Array = []
	var emitted: Variant

	func leaf(other: Object):
		events.append("leaf_before")
		var checked = References.require_receiver(other)
		if checked.kind == Completion.Kind.THROW:
			emitted = checked
			return checked
		var value = checked.payload.value
		events.append("leaf_after")
		return Completion.normal_value(value)

	func middle(other: Object):
		events.append("middle_before")
		var completion = leaf(other)
		if completion.kind == Completion.Kind.THROW:
			return completion
		events.append("middle_after")
		return completion

	func outer(other: Object):
		events.append("outer_before")
		var completion = middle(other)
		if completion.kind == Completion.Kind.THROW:
			return completion
		events.append("outer_after")
		return completion


func _initialize() -> void:
	var matches: Dictionary = {}
	var receiver := Holder.new()
	var normal = References.require_receiver(receiver)
	matches["nonnull_same_receiver"] = normal.kind == Completion.Kind.NORMAL_VALUE and is_same(normal.payload, receiver)
	var abrupt = References.require_receiver(null)
	var throwable: Object = abrupt.payload
	matches["null_throws"] = abrupt.kind == Completion.Kind.THROW and throwable != null
	matches["npe_identity"] = Identity.matches_type(throwable, "java.lang.NullPointerException")
	matches["runtime_exception_identity"] = Identity.matches_type(throwable, "java.lang.RuntimeException")
	matches["exception_identity"] = Identity.matches_type(throwable, "java.lang.Exception")
	matches["throwable_identity"] = Identity.matches_type(throwable, "java.lang.Throwable")
	matches["object_identity"] = Identity.matches_type(throwable, "java.lang.Object")
	matches["unrelated_rejected"] = not Identity.matches_type(throwable, "java.lang.Error")
	matches["fake_class_name_rejected"] = not Identity.matches_type(FakeException.new(), "java.lang.NullPointerException")
	matches["null_not_throwable"] = not Identity.matches_type(null, "java.lang.Throwable")
	matches["fresh_throwables"] = not is_same(throwable, References.require_receiver(null).payload)
	var graph := SelectedGraph.new()
	var result = graph.outer(null)
	matches["same_throwable_across_callers"] = is_same(result, graph.emitted) and is_same(result.payload, graph.emitted.payload) and Identity.matches_type(result.payload, "java.lang.NullPointerException")
	matches["source_order_preserved"] = graph.events == ["outer_before", "middle_before", "leaf_before"]
	var normal_graph := SelectedGraph.new()
	var normal_result = normal_graph.outer(receiver)
	matches["nonnull_callers_continue"] = normal_result.kind == Completion.Kind.NORMAL_VALUE and normal_result.payload == 7 and normal_graph.events == ["outer_before", "middle_before", "leaf_before", "leaf_after", "middle_after", "outer_after"]
	var version := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [version.major, version.minor, version.patch, version.status, version.build, str(version.hash).left(9)]
	print("JAVA_NULL_REFERENCE " + JSON.stringify({"version": build, "matches": matches}))
	var passed := true
	for flag in matches.values():
		passed = passed and flag == true
	quit(0 if passed else 1)
