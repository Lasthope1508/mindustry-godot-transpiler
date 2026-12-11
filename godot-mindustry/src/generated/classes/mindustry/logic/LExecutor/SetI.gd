# Generated from Mindustry upstream.
# Source: mindustry/logic/LExecutor.java
# Do not edit by hand.
extends RefCounted

const JAVA_QUALIFIED_NAME := "mindustry.logic.LExecutor.SetI"
const JAVA_ENCLOSING_TYPE := "mindustry.logic.LExecutor"
const JAVA_PACKAGE := "mindustry.logic"
const JAVA_KIND := "class"
const JAVA_NAME := "SetI"
const JAVA_EXTENDS := ""
const JAVA_IMPLEMENTS := ["LInstruction"]
const JAVA_FIELDS := [{"modifiers": ["public"], "name": "from", "type": "LVar"}, {"modifiers": ["public"], "name": "to", "type": "LVar"}]
const JAVA_CONSTRUCTORS := [{"modifiers": ["public"], "name": "SetI", "parameters": [{"name": "from", "type": "LVar", "varargs": false}, {"name": "to", "type": "LVar", "varargs": false}]}, {"modifiers": [], "name": "SetI", "parameters": []}]
const JAVA_METHODS := [{"modifiers": ["public"], "name": "run", "parameters": [{"name": "exec", "type": "LExecutor", "varargs": false}], "return_type": ""}]
const JAVA_ENUM_CONSTANTS := []

var from: Object = null
var to: Object = null

func _init(_args: Array = []):
	assert(_args.size() == 0 or _args.size() == 2, "SetI requires source zeroarg or two-reference constructor")
	if _args.size() == 2:
		assert(_args[0] == null or _args[0] is Object, "SetI.from requires nullable LVar")
		assert(_args[1] == null or _args[1] is Object, "SetI.to requires nullable LVar")
		self.from = _args[0]
		self.to = _args[1]

func java_method_run_0(_args: Array = []) -> Variant:
	assert(_args.size() == 1, "SetI.run requires source exec argument, which its body does not read")
	var _java_to_completion = load("res://src/runtime/JavaReferenceOperations.gd").require_receiver(to)
	if _java_to_completion.kind == load("res://src/runtime/JavaCompletion.gd").Kind.THROW:
		return _java_to_completion
	if not to.constant:
		var _java_set_completion = to.java_method_set_14([from])
		if _java_set_completion.kind == load("res://src/runtime/JavaCompletion.gd").Kind.THROW:
			return _java_set_completion
		assert(_java_set_completion.kind == load("res://src/runtime/JavaCompletion.gd").Kind.NORMAL_VOID, "SetI requires a participating source void override")
	return load("res://src/runtime/JavaCompletion.gd").normal_void()
