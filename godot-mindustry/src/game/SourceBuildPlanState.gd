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
