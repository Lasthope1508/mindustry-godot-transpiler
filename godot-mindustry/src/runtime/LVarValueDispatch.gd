# Closed generated value-call boundary. No additional source-method credit.
# Production entries come only from guarded source emission; witnesses are separate.
# Direct host calls to underscore helpers are not generated Java entrypoints.
extends RefCounted

const Cohort = preload("res://src/generated/value_dispatch/LVarValueCohort.gd")
const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const References = preload("res://src/runtime/JavaReferenceOperations.gd")
const Exceptions = preload("res://src/runtime/JavaExceptionIdentity.gd")


static func invoke_obj(receiver: Object) -> Variant:
	return _invoke(receiver, "mindustry.logic.LVar.obj()", Cohort.METHODS)


static func invoke_num(receiver: Object) -> Variant:
	return _invoke(receiver, "mindustry.logic.LVar.num()", Cohort.METHODS)


static func _invoke(receiver: Object, descriptor: String, methods: Dictionary) -> Variant:
	if descriptor != "mindustry.logic.LVar.obj()" and descriptor != "mindustry.logic.LVar.num()":
		return Failure.new("unsupported_source_descriptor", descriptor)
	if receiver == null:
		return References.require_receiver(null)
	var actual: Script = receiver.get_script()
	var admitted := false
	for entry in methods.get(descriptor, []):
		if actual != entry.script:
			continue
		var current: Script = actual
		var chain_matches := true
		var chain_hashes: Array = entry.get("chain_sha256", [])
		if chain_hashes.size() != entry.chain.size() or chain_hashes.is_empty() or chain_hashes[0] != entry.sha256:
			return Failure.new("unvalidated_script_chain", descriptor)
		for index in range(entry.chain.size()):
			var expected: Script = entry.chain[index]
			if current != expected:
				chain_matches = false
				break
			# Validate every loaded ancestor, including no-override intermediates.
			var loaded_digest: String = current.source_code.replace("\r\n", "\n").sha256_text()
			var disk_digest: String = FileAccess.get_file_as_string(current.resource_path).replace("\r\n", "\n").sha256_text()
			if loaded_digest != chain_hashes[index] or disk_digest != chain_hashes[index]:
				return Failure.new("changed_receiver_source", descriptor)
			current = current.get_base_script()
		if not chain_matches or current != null:
			return Failure.new("unexpected_script_ancestry", descriptor)
		# No reflection/has_method/receiver marker grants admission.
		admitted = true
		break
	if not admitted:
		return Failure.new("unregistered_receiver", descriptor)
	var result: Variant
	if descriptor == "mindustry.logic.LVar.obj()":
		result = receiver.java_invoke_obj__()
	else:
		result = receiver.java_invoke_num__()
	return _validate_result(result, descriptor)


static func _validate_result(result: Variant, descriptor: String) -> Variant:
	if descriptor != "mindustry.logic.LVar.obj()" and descriptor != "mindustry.logic.LVar.num()":
		return Failure.new("unsupported_source_descriptor", descriptor)
	if typeof(result) != TYPE_OBJECT or result == null:
		return Failure.new("malformed_value_carrier", descriptor)
	if result.get_script() == Failure:
		return result
	if result.get_script() != Completion:
		return Failure.new("malformed_value_carrier", descriptor)
	if result.kind == Completion.Kind.THROW:
		if typeof(result.payload) != TYPE_OBJECT or not Exceptions.matches_type(result.payload, "java.lang.Throwable"):
			return Failure.new("malformed_source_throwable", descriptor)
		return result
	if result.kind != Completion.Kind.NORMAL_VALUE:
		return Failure.new("unexpected_completion_kind", descriptor)
	if descriptor == "mindustry.logic.LVar.num()":
		if typeof(result.payload) != TYPE_FLOAT:
			return Failure.new("unsupported_double_payload", descriptor)
	elif result.payload != null and typeof(result.payload) != TYPE_OBJECT:
		# Host primitive/string boxing/reference adapters are not silently assumed.
		return Failure.new("unsupported_reference_payload", descriptor)
	return result
