# Source: core/src/mindustry/entities/units/BuildPlan.java, pinned upstream.
# Pure frame helpers only; generated BuildPlan method dispatch and live-world
# construction/mutation are separate integration work, not implemented here.

# BuildPlan.samePos(BuildPlan other), Java83-85: only x and y participate.
# Both frames must provide their source coordinates; Java has no null guard.
static func source_build_plan_same_pos_state(frame: Dictionary, other: Dictionary) -> Dictionary:
	return {"same_pos": frame["x"] == other["x"] and frame["y"] == other["y"]}


# BuildPlan.copy(), Java111-123, manually copies nine fields into a new plan.
# References block/config are shared. Unlike Object.clone(), the omitted
# stuck/cachedValid/worldContext fields retain the new instance's defaults:
# Java28 declares the two booleans (default false); Java30 sets worldContext=true.
static func source_build_plan_copy_state(frame: Dictionary) -> Dictionary:
	var copy: Dictionary = {
		"x": frame["x"],
		"y": frame["y"],
		"rotation": frame["rotation"],
		"block": frame["block"],
		"breaking": frame["breaking"],
		"config": frame["config"],
		"progress": frame["progress"],
		"initialized": frame["initialized"],
		"animScale": frame["animScale"],
		"stuck": false,
		"cachedValid": false,
		"worldContext": true,
	}
	return {"copy": copy}


# BuildPlan.set(int x, int y, int rotation, Block block), Java133-140.
# Reuse N1360's facade; selected Block is null or an explicit Dictionary
# projection carrying CURRENT rotate/lockRotation fields. No copied formula.
# Full existing twelve-field receiver: N3000 copy defaults do not apply.
static func source_build_plan_set_state(frame: Dictionary, x: int, y: int, rotation: int, block: Variant) -> Dictionary:
	frame["x"] = x
	frame["y"] = y
	if block != null:
		frame["rotation"] = preload("res://src/game/SourceBlockPlanState.gd").plan_rotation_state(block["rotate"], block["lockRotation"], rotation)["plan_rotation"]
	frame["block"] = block
	frame["breaking"] = false
	return {"plan": frame}
