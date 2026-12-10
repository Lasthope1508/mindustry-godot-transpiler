# Generated from Mindustry upstream.
# Source: mindustry/logic/LVar.java
# Do not edit by hand.
extends RefCounted

const JAVA_QUALIFIED_NAME := "mindustry.logic.LVar"
const JAVA_ENCLOSING_TYPE := ""
const JAVA_RESOLVED_SIGNATURES := [{"method": "java_invoke_obj__", "resolved_parameter_types": [], "source_descriptor": "mindustry.logic.LVar.obj()"}, {"method": "java_invoke_num__", "resolved_parameter_types": [], "source_descriptor": "mindustry.logic.LVar.num()"}]
const JAVA_PACKAGE := "mindustry.logic"
const JAVA_KIND := "class"
const JAVA_NAME := "LVar"
const JAVA_EXTENDS := ""
const JAVA_IMPLEMENTS := []
const JAVA_FIELDS := [{"modifiers": ["final", "public"], "name": "name", "type": "String"}, {"modifiers": ["public"], "name": "id", "type": "int"}, {"modifiers": ["public"], "name": "isobj", "type": "boolean"}, {"modifiers": ["public"], "name": "constant", "type": "boolean"}, {"modifiers": ["public"], "name": "objval", "type": "Object"}, {"modifiers": ["public"], "name": "numval", "type": "double"}, {"modifiers": ["public"], "name": "syncTime", "type": "long"}]
const JAVA_CONSTRUCTORS := [{"modifiers": ["public"], "name": "LVar", "parameters": [{"name": "name", "type": "String", "varargs": false}]}, {"modifiers": ["public"], "name": "LVar", "parameters": [{"name": "name", "type": "String", "varargs": false}, {"name": "id", "type": "int", "varargs": false}]}, {"modifiers": ["public"], "name": "LVar", "parameters": [{"name": "name", "type": "String", "varargs": false}, {"name": "id", "type": "int", "varargs": false}, {"name": "constant", "type": "boolean", "varargs": false}]}]
const JAVA_METHODS := [{"modifiers": ["public"], "name": "building", "parameters": [], "return_type": "Building"}, {"modifiers": ["public"], "name": "obj", "parameters": [], "return_type": "Object"}, {"modifiers": ["public"], "name": "team", "parameters": [], "return_type": "Team"}, {"modifiers": ["public"], "name": "bool", "parameters": [], "return_type": "boolean"}, {"modifiers": ["public"], "name": "num", "parameters": [], "return_type": "double"}, {"modifiers": ["public"], "name": "numOrNan", "parameters": [], "return_type": "double"}, {"modifiers": ["public"], "name": "numf", "parameters": [], "return_type": "float"}, {"modifiers": ["public"], "name": "numfWorld", "parameters": [], "return_type": "float"}, {"modifiers": ["public"], "name": "numfOrNan", "parameters": [], "return_type": "float"}, {"modifiers": ["public"], "name": "numi", "parameters": [], "return_type": "int"}, {"modifiers": ["public"], "name": "setbool", "parameters": [{"name": "value", "type": "boolean", "varargs": false}], "return_type": ""}, {"modifiers": ["public"], "name": "setnum", "parameters": [{"name": "value", "type": "double", "varargs": false}], "return_type": ""}, {"modifiers": ["public"], "name": "setobj", "parameters": [{"name": "value", "type": "Object", "varargs": false}], "return_type": ""}, {"modifiers": ["public"], "name": "setconst", "parameters": [{"name": "value", "type": "Object", "varargs": false}], "return_type": ""}, {"modifiers": ["public"], "name": "set", "parameters": [{"name": "other", "type": "LVar", "varargs": false}], "return_type": ""}, {"modifiers": ["public", "static"], "name": "invalid", "parameters": [{"name": "d", "type": "double", "varargs": false}], "return_type": "boolean"}, {"modifiers": ["public"], "name": "toString", "parameters": [], "return_type": "String"}]
const JAVA_ENUM_CONSTANTS := []

var name: Variant = null
var id: int = 0
var isobj: bool = false
var constant: bool = false
var objval: Variant = null
var numval: float = 0.0
var syncTime: int = 0

func _init(name: Variant, id: int = -1, constant: bool = false):
	assert(name == null or typeof(name) == TYPE_STRING, "LVar name requires nullable String")
	assert(id >= -2147483648 and id <= 2147483647, "LVar id requires source int32")
	self.name = name
	self.id = id
	self.constant = constant

func java_method_building_0(_args: Array = []) -> Variant:
	return null

func java_invoke_obj__(_args: Array = []) -> Variant:
	assert(_args.size() == 0, "LVar.obj requires 0 source arguments")
	return load("res://src/runtime/JavaCompletion.gd").normal_value(objval if isobj else null)

func java_method_obj_1(_args: Array = []) -> Variant:
	assert(_args.size() == 0, "LVar.obj requires 0 source arguments")
	return objval if isobj else null

func java_method_team_2(_args: Array = []) -> Variant:
	return null

func java_method_bool_3(_args: Array = []) -> bool:
	assert(_args.size() == 0, "LVar.bool requires 0 source arguments")
	return objval != null if isobj else absf(numval) >= 0.00001

func java_invoke_num__(_args: Array = []) -> Variant:
	assert(_args.size() == 0, "LVar.num requires 0 source arguments")
	if isobj:
		return load("res://src/runtime/JavaCompletion.gd").normal_value(1.0 if objval != null else 0.0)
	return load("res://src/runtime/JavaCompletion.gd").normal_value(0.0 if load("res://src/generated/classes/mindustry/logic/LVar.gd").java_method_invalid_15([numval]) else numval)

func java_method_num_4(_args: Array = []) -> float:
	assert(_args.size() == 0, "LVar.num requires 0 source arguments")
	if isobj:
		return 1.0 if objval != null else 0.0
	return 0.0 if load("res://src/generated/classes/mindustry/logic/LVar.gd").java_method_invalid_15([numval]) else numval

func java_method_numOrNan_5(_args: Array = []) -> float:
	assert(_args.size() == 0, "LVar.numOrNan requires 0 source arguments")
	if isobj:
		return 1.0 if objval != null else NAN
	return 0.0 if load("res://src/generated/classes/mindustry/logic/LVar.gd").java_method_invalid_15([numval]) else numval

func java_method_numf_6(_args: Array = []) -> float:
	assert(_args.size() == 0, "LVar.numf requires 0 source arguments")
	if isobj:
		return 1.0 if objval != null else 0.0
	return 0.0 if load("res://src/generated/classes/mindustry/logic/LVar.gd").java_method_invalid_15([numval]) else PackedFloat32Array([numval])[0]

func java_method_numfWorld_7(_args: Array = []) -> Variant:
	return null

func java_method_numfOrNan_8(_args: Array = []) -> float:
	assert(_args.size() == 0, "LVar.numfOrNan requires 0 source arguments")
	if isobj:
		return 1.0 if objval != null else NAN
	return 0.0 if load("res://src/generated/classes/mindustry/logic/LVar.gd").java_method_invalid_15([numval]) else PackedFloat32Array([numval])[0]

func java_method_numi_9(_args: Array = []) -> int:
	assert(_args.size() == 0, "LVar.numi requires 0 source arguments")
	var _java_num_result: float = self.java_method_num_4()
	if is_nan(_java_num_result):
		return 0
	if _java_num_result >= 2147483647.0:
		return 2147483647
	if _java_num_result <= -2147483648.0:
		return -2147483648
	return int(_java_num_result)

func java_method_setbool_10(_args: Array = []) -> void:
	assert(_args.size() == 1, "LVar.setbool requires 1 source arguments")
	assert(typeof(_args[0]) == TYPE_BOOL, "LVar.setbool requires boolean value")
	self.java_method_setnum_11([1.0 if _args[0] else 0.0])

func java_method_setnum_11(_args: Array = []) -> void:
	assert(_args.size() == 1, "LVar.setnum requires 1 source arguments")
	if constant:
		return
	assert(typeof(_args[0]) in [TYPE_INT, TYPE_FLOAT], "LVar.setnum requires double value")
	var value: float = float(_args[0])
	if load("res://src/generated/classes/mindustry/logic/LVar.gd").java_method_invalid_15([value]):
		objval = null
		isobj = true
	else:
		numval = value
		objval = null
		isobj = false

func java_method_setobj_12(_args: Array = []) -> void:
	assert(_args.size() == 1, "LVar.setobj requires 1 source arguments")
	if constant:
		return
	objval = _args[0]
	isobj = true

func java_method_setconst_13(_args: Array = []) -> void:
	assert(_args.size() == 1, "LVar.setconst requires 1 source arguments")
	objval = _args[0]
	isobj = true

func java_method_set_14(_args: Array = []) -> Variant:
	assert(_args.size() == 1, "LVar.set requires 1 source arguments")
	assert(_args[0] == null or _args[0] is Object, "LVar.set requires nullable LVar other")
	var other: Object = _args[0]
	if other != null:
		var _java_other_script: Script = other.get_script()
		while _java_other_script != null and _java_other_script != load("res://src/generated/classes/mindustry/logic/LVar.gd"):
			_java_other_script = _java_other_script.get_base_script()
		assert(_java_other_script != null, "LVar.set requires actual LVar ancestry")
	var _java_other_completion = load("res://src/runtime/JavaReferenceOperations.gd").require_receiver(other)
	if _java_other_completion.kind == load("res://src/runtime/JavaCompletion.gd").Kind.THROW:
		return _java_other_completion
	isobj = other.isobj
	if isobj:
		objval = other.objval
	else:
		numval = 0.0 if load("res://src/generated/classes/mindustry/logic/LVar.gd").java_method_invalid_15([other.numval]) else other.numval
	return load("res://src/runtime/JavaCompletion.gd").normal_void()

static func java_method_invalid_15(_args: Array = []) -> bool:
	assert(_args.size() == 1, "LVar.invalid requires 1 source arguments")
	assert(typeof(_args[0]) in [TYPE_INT, TYPE_FLOAT], "LVar.invalid requires double d")
	var d: float = float(_args[0])
	return is_nan(d) or is_inf(d)

func java_method_toString_16(_args: Array = []) -> Variant:
	return null
