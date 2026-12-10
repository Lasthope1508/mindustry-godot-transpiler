# Default source Object.equals plus synthetic virtual witnesses only.
# Does not certify a closed production equals cohort or Structs.eq yet.
extends SceneTree

const Reference = preload("res://src/runtime/JavaObjectReference.gd")
const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const NPE = preload("res://src/runtime/java_lang/NullPointerException.gd")

class Inherited:
	extends "res://src/runtime/JavaObjectReference.gd"
	var value := 17

class Overriding:
	extends "res://src/runtime/JavaObjectReference.gd"
	var receiver: WeakRef
	var throwable := NPE.new()
	var emitted: Variant
	func java_invoke_equals__java_lang_Object(_args: Array = []) -> Variant:
		receiver = weakref(self)
		emitted = Completion.throwing(throwable)
		return emitted


func _initialize() -> void:
	var matches := evaluate()
	var v := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [v.major, v.minor, v.patch, v.status, v.build, str(v.hash).left(9)]
	print("JAVA_OBJECT_REFERENCE " + JSON.stringify({"version": build, "matches": matches}))
	quit(0 if matches.values().all(func(value): return value == true) else 1)


static func evaluate() -> Dictionary:
	var matches := {}
	var first := Reference.new()
	var second := Reference.new()
	var same = first.java_invoke_equals__java_lang_Object([first])
	matches["normal_boolean"] = same is Completion and same.kind == Completion.Kind.NORMAL_VALUE and typeof(same.payload) == TYPE_BOOL
	matches["same_reference_true"] = same.payload == true
	matches["different_allocation_false"] = first.java_invoke_equals__java_lang_Object([second]).payload == false
	matches["null_false"] = first.java_invoke_equals__java_lang_Object([null]).payload == false
	var inherited := Inherited.new()
	var equal_fields := Inherited.new()
	matches["equal_fields_do_not_make_identity"] = inherited.value == equal_fields.value and inherited.java_invoke_equals__java_lang_Object([equal_fields]).payload == false
	matches["inherited_identity_same_receiver"] = inherited.java_invoke_equals__java_lang_Object([inherited]).payload == true
	matches["inherited_distinct_false"] = inherited.java_invoke_equals__java_lang_Object([first]).payload == false
	var overridden: Object = Overriding.new()
	var abrupt: Variant = overridden.java_invoke_equals__java_lang_Object([first])
	matches["canonical_override_same_receiver"] = is_same(overridden.receiver.get_ref(), overridden)
	matches["canonical_throw_same_carrier"] = is_same(abrupt, overridden.emitted) and abrupt.kind == Completion.Kind.THROW
	matches["canonical_throw_same_throwable"] = is_same(abrupt.payload, overridden.throwable)
	matches["scalar_argument_refused"] = first.java_invoke_equals__java_lang_Object([17]) is Failure
	matches["dictionary_argument_refused"] = first.java_invoke_equals__java_lang_Object([{"value": 17}]) is Failure
	matches["wrong_arity_refused"] = first.java_invoke_equals__java_lang_Object([]) is Failure and first.java_invoke_equals__java_lang_Object([first, second]) is Failure
	matches["source_object_argument_unchanged"] = second.java_invoke_equals__java_lang_Object([first]).payload == false and first.java_invoke_equals__java_lang_Object([first]).payload == true
	return matches
