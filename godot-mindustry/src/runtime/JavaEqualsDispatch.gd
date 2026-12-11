# Selected Object.equals invocation boundary. Cohort is closed and source-pinned.
# Null receiver is Java THROW; unsupported host ABI is separate refusal.
extends RefCounted

const Cohort = preload("res://src/generated/value_dispatch/JavaEqualsCohort.gd")
const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const References = preload("res://src/runtime/JavaReferenceOperations.gd")
const Exceptions = preload("res://src/runtime/JavaExceptionIdentity.gd")
const DESCRIPTOR := "java.lang.Object.equals(java.lang.Object)"


static func invoke(receiver: Object, obj: Variant) -> Variant:
	if receiver == null:
		return References.require_receiver(null)
	if not _admitted(receiver, Cohort.ENTRIES):
		return Failure.new("unsupported_equals_receiver", DESCRIPTOR)
	if obj != null and (typeof(obj) != TYPE_OBJECT or not _admitted(obj, Cohort.ENTRIES)):
		return Failure.new("unsupported_equals_argument", DESCRIPTOR)
	# Virtual call on the same receiver AFTER exact source/ancestry admission.
	return _validate_result(receiver.java_invoke_equals__java_lang_Object([obj]))


static func _admitted(receiver: Object, entries: Array) -> bool:
	if receiver == null:
		return false
	var actual: Script = receiver.get_script()
	for entry in entries:
		if actual != entry.script:
			continue
		if entry.chain.is_empty() or entry.chain.size() != entry.chain_sha256.size():
			return false
		var current: Script = actual
		for index in range(entry.chain.size()):
			if current == null or current != entry.chain[index]:
				return false
			var loaded: String = current.source_code.replace("\r\n", "\n").sha256_text()
			var disk: String = FileAccess.get_file_as_string(current.resource_path).replace("\r\n", "\n").sha256_text()
			if loaded != entry.chain_sha256[index] or disk != entry.chain_sha256[index]:
				return false
			current = current.get_base_script()
		if current != null:
			return false
		if entry.get("construction_invariant", false):
			return receiver.adapter_is_constructed()
		return true
	return false


static func _validate_result(result: Variant) -> Variant:
	if typeof(result) != TYPE_OBJECT or result == null:
		return Failure.new("malformed_equals_carrier", DESCRIPTOR)
	if result.get_script() == Failure:
		return result
	if result.get_script() != Completion:
		return Failure.new("malformed_equals_carrier", DESCRIPTOR)
	if result.kind == Completion.Kind.THROW:
		if typeof(result.payload) != TYPE_OBJECT or not Exceptions.matches_type(result.payload, "java.lang.Throwable"):
			return Failure.new("malformed_equals_throwable", DESCRIPTOR)
		return result
	if result.kind != Completion.Kind.NORMAL_VALUE or typeof(result.payload) != TYPE_BOOL:
		return Failure.new("malformed_equals_boolean", DESCRIPTOR)
	return result
