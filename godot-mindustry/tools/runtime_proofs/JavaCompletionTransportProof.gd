# Compatibility protocol proof only. Caller/callback graph below is a fixture,
# not generated gameplay, and its opaque Throwable has no claimed Java ancestry.
extends SceneTree

const Completion = preload("res://src/runtime/JavaCompletion.gd")

class SelectedGraph:
	extends RefCounted
	var events: Array = []
	var throwable := RefCounted.new()
	var emitted: Variant
	var inner_throwable: Object
	var inner_completion: Variant

	func leaf(abrupt: bool):
		events.append("leaf_before")
		if abrupt:
			emitted = Completion.throwing(throwable)
			return emitted
		events.append("leaf_after")
		return Completion.normal_value(23)

	func middle(abrupt: bool):
		events.append("middle_before")
		var completion = leaf(abrupt)
		if completion.kind == Completion.Kind.THROW:
			return completion
		events.append("middle_after")
		return completion

	func outer(abrupt: bool):
		events.append("outer_before")
		var completion = middle(abrupt)
		if completion.kind == Completion.Kind.THROW:
			return completion
		events.append("outer_after")
		return completion

	func handler(abrupt: bool):
		events.append("handler_before")
		if abrupt:
			return Completion.throwing(throwable)
		events.append("handler_after")
		return Completion.normal_void()

	func incrementer(abrupt: bool):
		events.append("incrementer_before")
		if abrupt:
			return Completion.throwing(throwable)
		events.append("incrementer_after")
		return Completion.normal_void()

	func invoke_callbacks(handler_abrupt: bool, incrementer_abrupt: bool):
		var completion = handler(handler_abrupt)
		if completion.kind == Completion.Kind.THROW:
			return completion
		completion = incrementer(incrementer_abrupt)
		if completion.kind == Completion.Kind.THROW:
			return completion
		events.append("callbacks_after")
		return Completion.normal_void()

	func reentrant_handler():
		events.append("handler_before")
		var inner := SelectedGraph.new()
		inner_completion = inner.outer(true)
		inner_throwable = inner.throwable
		# Deliberate host proof boundary consumes the inner result. This is NOT
		# an implementation or certification of Java catch/finally semantics.
		events.append("handler_after")
		return Completion.normal_void()

	func invoke_reentrant():
		var completion = reentrant_handler()
		if completion.kind == Completion.Kind.THROW:
			return completion
		completion = incrementer(false)
		if completion.kind == Completion.Kind.THROW:
			return completion
		return Completion.normal_void()


func _initialize() -> void:
	var matches: Dictionary = {}
	var value = Completion.normal_value(19)
	var nil_value = Completion.normal_value(null)
	var void_value = Completion.normal_void()
	matches["normal_value"] = value.kind == Completion.Kind.NORMAL_VALUE and value.payload == 19
	matches["normal_null_distinct_from_void"] = nil_value.kind != void_value.kind and nil_value.payload == null and void_value.payload == null
	matches["void_normal"] = void_value.kind == Completion.Kind.NORMAL_VOID
	var graph := SelectedGraph.new()
	var abrupt = graph.outer(true)
	matches["throw_same_object"] = abrupt.kind == Completion.Kind.THROW and is_same(abrupt.payload, graph.throwable)
	matches["throw_same_completion"] = is_same(abrupt, graph.emitted)
	matches["partial_mutations"] = graph.events == ["outer_before", "middle_before", "leaf_before"]
	matches["leaf_stops"] = not graph.events.has("leaf_after")
	matches["middle_stops"] = not graph.events.has("middle_after")
	matches["outer_stops"] = not graph.events.has("outer_after")
	var normal_graph := SelectedGraph.new()
	var normal = normal_graph.outer(false)
	matches["normal_all_callers_continue"] = normal.kind == Completion.Kind.NORMAL_VALUE and normal.payload == 23 and normal_graph.events == ["outer_before", "middle_before", "leaf_before", "leaf_after", "middle_after", "outer_after"]
	var callbacks := SelectedGraph.new()
	var callbacks_result = callbacks.invoke_callbacks(false, false)
	matches["normal_callback_order"] = callbacks_result.kind == Completion.Kind.NORMAL_VOID and callbacks.events == ["handler_before", "handler_after", "incrementer_before", "incrementer_after", "callbacks_after"]
	var handler_failure := SelectedGraph.new()
	var handler_result = handler_failure.invoke_callbacks(true, false)
	matches["callback_throw_stops_incrementer"] = handler_result.kind == Completion.Kind.THROW and is_same(handler_result.payload, handler_failure.throwable) and handler_failure.events == ["handler_before"]
	var incrementer_failure := SelectedGraph.new()
	var incrementer_result = incrementer_failure.invoke_callbacks(false, true)
	matches["incrementer_throw_preserves_handler"] = incrementer_result.kind == Completion.Kind.THROW and is_same(incrementer_result.payload, incrementer_failure.throwable) and incrementer_failure.events == ["handler_before", "handler_after", "incrementer_before"]
	var reentrant := SelectedGraph.new()
	var reentrant_result = reentrant.invoke_reentrant()
	matches["reentrant_no_context_bleed"] = reentrant_result.kind == Completion.Kind.NORMAL_VOID and reentrant.inner_completion.kind == Completion.Kind.THROW and is_same(reentrant.inner_completion.payload, reentrant.inner_throwable) and reentrant.events == ["handler_before", "handler_after", "incrementer_before", "incrementer_after"]
	matches["independent_throwables"] = not is_same(abrupt.payload, reentrant.inner_throwable)
	matches["normal_false_zero_not_throw"] = Completion.normal_value(false).kind == Completion.Kind.NORMAL_VALUE and Completion.normal_value(0).kind == Completion.Kind.NORMAL_VALUE
	var engine_version := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [engine_version.major, engine_version.minor, engine_version.patch, engine_version.status, engine_version.build, str(engine_version.hash).left(9)]
	print("JAVA_COMPLETION_TRANSPORT " + JSON.stringify({"version": build, "matches": matches}))
	var passed := true
	for flag in matches.values():
		passed = passed and flag == true
	quit(0 if passed else 1)
