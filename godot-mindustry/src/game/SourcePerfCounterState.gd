extends RefCounted
class_name SourcePerfCounterState

# PerfCounter.begin() (N2756, PerfCounter.java:28-31):
# nanos precomputed -- began set true and
# beginTime stored unconditionally. Java order
# before end/valueMs/rawValueMs.
static func source_perf_counter_begin_state(now_nanos: int) -> Dictionary:
	return {"began": true, "begin_time": now_nanos}

# PerfCounter.end() (N2756, PerfCounter.java:33-37):
# !began returns before any mean add; otherwise
# began clears and the mean_add descriptor carries
# delta = now_nanos - begin_time computed in GD
# (Time.timeSinceNanos). After begin in Java order.
static func source_perf_counter_end_state(began: bool, begin_time: int, now_nanos: int) -> Dictionary:
	if not began:
		return {"began": false, "mean_added": false, "delta_nanos": 0, "ops": []}
	var delta: int = now_nanos - begin_time
	return {"began": false, "mean_added": true, "delta_nanos": delta, "ops": [["mean_add", delta]]}

# PerfCounter.valueMs() (N2756, PerfCounter.java:40-46):
# refresh only when now_millis - value_refresh_time
# > 100 (strict, refreshTimeMillis); the refresh
# leg delegates the rawValueMs sibling (N2600) and
# float32-rounds refreshValue (Java float field);
# the stale leg returns the stored value and time
# untouched. After end in Java order.
static func source_perf_counter_value_ms_state(value_refresh_time: int, now_millis: int, refresh_value: float, raw_mean_ns: float) -> Dictionary:
	if now_millis - value_refresh_time > 100:
		var raw: float = _perf_counter_f32(source_perf_counter_raw_value_ms_state(raw_mean_ns)["raw_value_ms"])
		return {"value_ms": raw, "refresh_value": raw, "value_refresh_time": now_millis, "refreshed": true}
	return {"value_ms": refresh_value, "refresh_value": refresh_value, "value_refresh_time": value_refresh_time, "refreshed": false}

static func _perf_counter_f32(value: float) -> float:
	var packed := PackedFloat32Array([value])
	return packed[0]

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
