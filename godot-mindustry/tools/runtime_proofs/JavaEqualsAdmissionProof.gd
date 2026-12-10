# Exact production base cohort and explicit negative receiver/result witnesses.
extends SceneTree

const Reference = preload("res://src/runtime/JavaObjectReference.gd")
const Dispatch = preload("res://src/runtime/JavaEqualsDispatch.gd")
const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const NPE = preload("res://src/runtime/java_lang/NullPointerException.gd")

class LegacyChild:
	extends "res://src/runtime/JavaObjectReference.gd"
	var effects: Array = []
	func equals(_obj: Object) -> bool:
		effects.append("legacy")
		return true

class CanonicalChild:
	extends LegacyChild
	func java_invoke_equals__java_lang_Object(_args: Array = []) -> Variant:
		effects.append("canonical")
		return Completion.normal_value(true)

class CompletionChild:
	extends "res://src/runtime/JavaCompletion.gd"


func _initialize() -> void:
	var matches := evaluate()
	var v := Engine.get_version_info()
	var build := "%s.%s.%s.%s.%s.%s" % [v.major,v.minor,v.patch,v.status,v.build,str(v.hash).left(9)]
	print("JAVA_EQUALS_ADMISSION " + JSON.stringify({"version":build,"matches":matches}))
	quit(0 if matches.values().all(func(value):return value == true) else 1)


static func evaluate() -> Dictionary:
	var matches := {}
	var first := Reference.new()
	var second := Reference.new()
	matches["same_reference_true"] = Dispatch.invoke(first, first).payload == true
	matches["different_reference_false"] = Dispatch.invoke(first, second).payload == false
	matches["null_argument_false"] = Dispatch.invoke(first, null).payload == false
	var nil = Dispatch.invoke(null, second)
	matches["null_receiver_source_npe"] = nil is Completion and nil.kind == Completion.Kind.THROW and nil.payload.get_script() == NPE
	matches["unknown_receiver_refused"] = Dispatch.invoke(RefCounted.new(), first) is Failure
	var legacy := LegacyChild.new()
	var canonical := CanonicalChild.new()
	matches["legacy_child_refused"] = Dispatch.invoke(legacy, first) is Failure
	matches["unknown_canonical_refused"] = Dispatch.invoke(canonical, first) is Failure
	matches["no_unknown_effects"] = legacy.effects.is_empty() and canonical.effects.is_empty()
	matches["scalar_argument_refused"] = Dispatch.invoke(first, 1) is Failure
	matches["unknown_argument_refused"] = Dispatch.invoke(first, canonical) is Failure and canonical.effects.is_empty()
	var script: Script = first.get_script()
	var source: String = script.source_code
	script.source_code = source + "\n# changed source\n"
	matches["changed_source_refused"] = Dispatch.invoke(first, second) is Failure
	script.source_code = source
	var normal: Variant = Completion.normal_value(false)
	matches["normal_bool_only"] = is_same(Dispatch._validate_result(normal),normal) and Dispatch._validate_result(Completion.normal_value(0)) is Failure
	matches["void_refused"] = Dispatch._validate_result(Completion.normal_void()) is Failure
	matches["fake_carrier_refused"] = Dispatch._validate_result({"kind":0,"payload":true}) is Failure
	var thrown: Variant = Completion.throwing(NPE.new())
	matches["real_throw_preserved"] = is_same(Dispatch._validate_result(thrown),thrown)
	matches["fake_throw_refused"] = Dispatch._validate_result(Completion.throwing(first)) is Failure
	var refusal: Variant = Failure.new("nested_failure",Dispatch.DESCRIPTOR)
	matches["refusal_preserved"] = is_same(Dispatch._validate_result(refusal),refusal)
	matches["completion_subclass_refused"] = Dispatch._validate_result(CompletionChild.new(Completion.Kind.NORMAL_VALUE,true)) is Failure
	return matches
