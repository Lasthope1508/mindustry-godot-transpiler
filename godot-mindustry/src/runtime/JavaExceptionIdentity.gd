# Closed identity lookup for the registered exception skeletons only.
# No host object's JAVA_NAME, property, or overridable method is trusted.
extends RefCounted

const CLASS_SCRIPTS := {
	"java.lang.Throwable": preload("res://src/runtime/java_lang/Throwable.gd"),
	"java.lang.Exception": preload("res://src/runtime/java_lang/Exception.gd"),
	"java.lang.RuntimeException": preload("res://src/runtime/java_lang/RuntimeException.gd"),
	"java.lang.NullPointerException": preload("res://src/runtime/java_lang/NullPointerException.gd"),
}


static func matches_type(throwable: Object, java_type: String) -> bool:
	if throwable == null:
		return false
	if java_type != "java.lang.Object" and not CLASS_SCRIPTS.has(java_type):
		return false
	var script: Script = throwable.get_script()
	while script != null:
		if java_type == "java.lang.Object":
			if script == CLASS_SCRIPTS["java.lang.Throwable"]:
				return true
		elif script == CLASS_SCRIPTS[java_type]:
			return true
		script = script.get_base_script()
	return false
