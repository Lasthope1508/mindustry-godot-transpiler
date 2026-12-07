# Generated from Mindustry upstream.
# Source: mindustry/world/blocks/logic/LogicBlock.java
# Do not edit by hand.
extends RefCounted

const JAVA_QUALIFIED_NAME := "mindustry.world.blocks.logic.LogicBlock.LogicLink"
const JAVA_ENCLOSING_TYPE := "mindustry.world.blocks.logic.LogicBlock"
const JAVA_PACKAGE := "mindustry.world.blocks.logic"
const JAVA_KIND := "class"
const JAVA_NAME := "LogicLink"
const JAVA_EXTENDS := ""
const JAVA_IMPLEMENTS := []
const JAVA_FIELDS := [{"modifiers": ["public"], "name": "valid", "type": "boolean"}, {"modifiers": ["public"], "name": "x", "type": "int"}, {"modifiers": ["public"], "name": "y", "type": "int"}, {"modifiers": ["public"], "name": "name", "type": "String"}, {"modifiers": ["public"], "name": "lastBuild", "type": "Building"}, {"modifiers": ["public"], "name": "logicVar", "type": "LVar"}]
const JAVA_CONSTRUCTORS := [{"modifiers": ["public"], "name": "LogicLink", "parameters": [{"name": "x", "type": "int", "varargs": false}, {"name": "y", "type": "int", "varargs": false}, {"name": "name", "type": "String", "varargs": false}, {"name": "valid", "type": "boolean", "varargs": false}]}]
const JAVA_METHODS := [{"modifiers": ["public"], "name": "trySet", "parameters": [{"name": "exec", "type": "LExecutor", "varargs": false}, {"name": "value", "type": "Object", "varargs": false}], "return_type": ""}, {"modifiers": ["public"], "name": "copy", "parameters": [], "return_type": "LogicLink"}]
const JAVA_ENUM_CONSTANTS := []

var valid: bool = false
var x: int = 0
var y: int = 0
var name: Variant = null
var lastBuild: Variant = null
var logicVar: Variant = null

func _init(x: int, y: int, name: Variant, valid: bool):
	assert(x >= -2147483648 and x <= 2147483647, "LogicLink x requires source int32")
	assert(y >= -2147483648 and y <= 2147483647, "LogicLink y requires source int32")
	assert(name == null or typeof(name) == TYPE_STRING, "LogicLink name requires nullable String")
	self.x = x
	self.y = y
	self.name = name
	self.valid = valid

func java_method_trySet_0(_args: Array = []) -> Variant:
	return null

func java_method_copy_1(_args: Array = []) -> Variant:
	return load("res://src/generated/classes/mindustry/world/blocks/logic/LogicBlock/LogicLink.gd").new(x, y, name, valid)
