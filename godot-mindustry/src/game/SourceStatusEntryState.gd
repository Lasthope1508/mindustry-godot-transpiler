# StatusEntry.java:14-18, pinned upstream. A full source-valid ten-field
# mutable receiver frame is supplied; extension keys remain untouched.
# Helper only: generated dispatch and live status lifecycle are deferred.
# Java set assigns just effect/time and returns this; do not reset dynamic
# multipliers, damageTime or armorOverride to field initializer values.
static func source_status_entry_set_state(frame: Dictionary, effect: Variant, time: float) -> Dictionary:
	frame["effect"] = effect
	frame["time"] = time
	return {"entry": frame}
