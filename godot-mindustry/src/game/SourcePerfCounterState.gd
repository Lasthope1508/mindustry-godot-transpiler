extends RefCounted
class_name SourcePerfCounterState

# PerfCounter.rawValueMs() (N2600, PerfCounter.java:49-51):
#     public float rawValueMs(){
#         return mean.rawMean() / Time.nanosPerMilli;
#     }
# A single pure accessor on the field `private
# WindowedMean mean = new WindowedMean(meanWindow);`
# (PerfCounter.java:26). rawMean() returns float
# (arc-core/src/arc/math/WindowedMean.java:87) and
# Time.nanosPerMilli = 1000000 (arc-core/src/arc/util/
# Time.java:19). The frame passes the precomputed
# mean in nanoseconds as a float, never a live
# WindowedMean object, and the function divides it
# by the float literal 1000000.0 so the result stays
# a float. PerfCounter is an enum (PerfCounter.java:
# 7-13, 7 values frame..render); this is the FIRST
# function in this file -- the perf-counter cluster
# opener (draft C8-24 §5); later PerfCounter slices
# append after it in Java order. This slice is
# CLEAN -- valueMs() (PerfCounter.java:42-48, the
# refresh-interval wrapper around rawValueMs()) is
# a different method and is NOT ported here.
static func source_perf_counter_raw_value_ms_state(raw_mean_ns: float) -> Dictionary:
	return {"raw_value_ms": raw_mean_ns / 1000000.0}

# PerfCounter.rawValueNs() (N2600, PerfCounter.java:53-55):
#     public long rawValueNs(){
#         return (long)mean.rawMean();
#     }
# A single pure accessor on the same `mean` field
# (PerfCounter.java:26). Java (long) TRUNCATES
# toward zero -- it does NOT round and does NOT
# floor -- and GD int() has the same semantics, so
# the function truncates the precomputed float mean
# with int(). The frame passes the precomputed mean
# in nanoseconds as a float, never a live
# WindowedMean object. TRAP: never use round() --
# 1500000.9 must give 1500000 and -1500000.9 must
# give -1500000. This is the sibling of rawValueMs()
# (N2600 E1): the same precomputed input, a
# different computation (divide by 1000000.0 vs
# cast to long); the proofs pin both on the same
# input.
static func source_perf_counter_raw_value_ns_state(raw_mean_ns: float) -> Dictionary:
	return {"raw_value_ns": int(raw_mean_ns)}
