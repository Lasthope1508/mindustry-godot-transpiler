# Generated from Mindustry upstream.
# Source: mindustry/entities/pattern/ShootPattern.java
# Do not edit by hand.
@abstract
extends RefCounted

const JAVA_PACKAGE := "mindustry.entities.pattern"
const JAVA_KIND := "interface"
const JAVA_NAME := "BulletHandler"
const JAVA_QUALIFIED_NAME := "mindustry.entities.pattern.ShootPattern.BulletHandler"
const JAVA_ENCLOSING_TYPE := "mindustry.entities.pattern.ShootPattern"
const JAVA_EXTENDS := ""
const JAVA_IMPLEMENTS := []
const JAVA_FIELDS := []
const JAVA_CONSTRUCTORS := []
const JAVA_METHODS := [{"modifiers": ["default"], "name": "shoot", "parameters": [{"name": "x", "type": "float", "varargs": false}, {"name": "y", "type": "float", "varargs": false}, {"name": "rotation", "type": "float", "varargs": false}, {"name": "delay", "type": "float", "varargs": false}], "return_type": ""}, {"modifiers": [], "name": "shoot", "parameters": [{"name": "x", "type": "float", "varargs": false}, {"name": "y", "type": "float", "varargs": false}, {"name": "rotation", "type": "float", "varargs": false}, {"name": "delay", "type": "float", "varargs": false}, {"name": "move", "type": "Mover", "varargs": false}], "return_type": ""}]
const JAVA_ENUM_CONSTANTS := []
const JAVA_RESOLVED_SIGNATURES := [{"method": "java_invoke_shoot__float_float_float_float", "resolved_parameter_types": ["float", "float", "float", "float"], "source_descriptor": "mindustry.entities.pattern.ShootPattern.BulletHandler.shoot(float,float,float,float)"}, {"method": "java_invoke_shoot__float_float_float_float_Mover", "resolved_parameter_types": ["float", "float", "float", "float", "mindustry.entities.Mover"], "source_descriptor": "mindustry.entities.pattern.ShootPattern.BulletHandler.shoot(float,float,float,float,mindustry.entities.Mover)"}]

func java_invoke_shoot__float_float_float_float(_args: Array = []) -> Variant:
	assert(_args.size() == 4, "BulletHandler default requires four source float arguments")
	assert(typeof(_args[0]) in [TYPE_INT, TYPE_FLOAT], "BulletHandler.x requires float")
	var x: float = PackedFloat32Array([_args[0]])[0]
	assert(typeof(_args[1]) in [TYPE_INT, TYPE_FLOAT], "BulletHandler.y requires float")
	var y: float = PackedFloat32Array([_args[1]])[0]
	assert(typeof(_args[2]) in [TYPE_INT, TYPE_FLOAT], "BulletHandler.rotation requires float")
	var rotation: float = PackedFloat32Array([_args[2]])[0]
	assert(typeof(_args[3]) in [TYPE_INT, TYPE_FLOAT], "BulletHandler.delay requires float")
	var delay: float = PackedFloat32Array([_args[3]])[0]
	var _java_shoot_completion = java_invoke_shoot__float_float_float_float_Mover([x, y, rotation, delay, null])
	if _java_shoot_completion.kind == load("res://src/runtime/JavaCompletion.gd").Kind.THROW:
		return _java_shoot_completion
	assert(_java_shoot_completion.kind == load("res://src/runtime/JavaCompletion.gd").Kind.NORMAL_VOID, "BulletHandler requires a participating source void override")
	return load("res://src/runtime/JavaCompletion.gd").normal_void()

@abstract
func java_invoke_shoot__float_float_float_float_Mover(_args: Array = []) -> Variant
