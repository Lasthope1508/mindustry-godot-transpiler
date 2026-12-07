extends RefCounted
class_name SourceGameServiceState

# GameService family (N2610, batch C8-26 SLOT-A5 --
# Tier A singles, the last slice of the batch).
# Only the pure accessor is ported here: the base
# GameService.enabled() constant. All inputs are
# precomputed frame values -- no live service
# object is read.

# GameService.enabled() (GameService.java:50-52):
#     public boolean enabled(){
#         return false;
#     }
# The base service is never enabled; the Steam
# subclass overrides enabled() with its own
# value. The GD function takes no input and
# returns the constant false in a one-key
# envelope.
static func source_game_service_enabled_state() -> Dictionary:
	return {"enabled": false}
