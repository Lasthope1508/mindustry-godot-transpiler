# Selected Object identity foundation for the Windows logic dependency chain.
# Source: OpenJDK17 Object.java:162-164, equals(Object obj): return (this == obj).
# Not a complete java.lang.Object implementation or an open invocation boundary.
extends RefCounted

const Completion = preload("res://src/runtime/JavaCompletion.gd")
const Failure = preload("res://src/runtime/JavaInfrastructureFailure.gd")
const JAVA_QUALIFIED_NAME := "java.lang.Object"
const SOURCE_ARTIFACT := "Microsoft OpenJDK 17.0.19.10-hotspot lib/src.zip"
const SOURCE_SHA256 := "4fb9d1f78f3d6dcdd8b206580d7bdeec30cb3560cc0c4c97690bbc09c99887f6"


func java_invoke_equals__java_lang_Object(_args: Array = []) -> Variant:
	# Physical ABI guards reject host inputs outside source Object/null. They do
	# not turn invalid host payloads into a Java false or a source Throwable.
	if _args.size() != 1:
		return Failure.new("unsupported_argument_arity", "java.lang.Object.equals(java.lang.Object)")
	var obj: Variant = _args[0]
	if obj != null and typeof(obj) != TYPE_OBJECT:
		return Failure.new("unsupported_reference_argument", "java.lang.Object.equals(java.lang.Object)")
	return Completion.normal_value(is_same(self, obj))
