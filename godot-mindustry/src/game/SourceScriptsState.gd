extends RefCounted
class_name SourceScriptsState

# Scripts family (N2610, batch C8-26 SLOT-A5 --
# Tier A singles, the last slice of the batch).
# Only the pure accessor is ported here:
# Scripts.hasErrored(). All inputs are
# precomputed frame values -- no live Scripts
# object is read.

# Scripts.hasErrored() (Scripts.java:40-42):
#     public boolean hasErrored(){
#         return errored;
#     }
# The errored field (Scripts.java:21) is set true
# when the global.js script fails to run in the
# constructor (Scripts.java:36-38). The frame
# carries it precomputed and the GD function
# returns it in a one-key envelope.
static func source_scripts_has_errored_state(errored: bool) -> Dictionary:
	return {"has_errored": errored}
