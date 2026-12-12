"""Register TypeIO.writeStatus(Writes, StatusEntry) (N2713, bundled).

TypeIO.writeStatus(Writes, StatusEntry) is one of the six bundled
TypeIO write composite methods of N2713
(batch C8-47 slice 3/5, C8-34 SLOT-B1, Tier B,
canonical-only -- TypeIO lives in io/, nothing
mirrors into the type JSONs).

FRAME APPROVAL: the TypeIO write-frame
(op-list descriptor [[kind, value], ...], kind
b/s/i/f/str/bytes, draft C8-34 section 6.1) was
approved by the main thread on 2026-12-12
~03:09 +07 for slots A1/A2/B1/C1. GD returns
the ordered write ops the Java body would
perform, with Java narrowing ((byte)/(short)
casts, write.b/s/i/f) replicated in GD; there
is no stream in GD. no null check: a null entry or null effect throws on entry.effect.id before any op, modeled as ops=[] plus throws=true. Otherwise short effect id then float time; only when effect.dynamic, a flag byte (bit per multiplier != 1f, bit 6 for armorOverride >= 0f) then the flagged floats in flag order. Boundaries are faithful: multiplier exactly 1f clears its bit, NaN sets it, armorOverride exactly 0f and -0.0 set bit 6. Effect id narrows to signed short; floats narrow to float32.

NOT a twin-register: java_method
`TypeIO.writeStatus(Writes, StatusEntry)` is 0-hit in the ledger
(whitespace-normalized, shorthand and raw-type
forms checked), the decl+body pair is 0-hit in
ledger exact_exprs, the registry has 0
`source_type_io_write_status_state` symbols and the GD symbol is 0-hit
before this slice (FREE-check at HEAD ba5e0d1f).

Bundled-slice note: this script registers ONLY
TypeIO.writeStatus(Writes, StatusEntry). The other five methods
of N2713 have their own register scripts and
merge into the SAME N2713 ledger entry (combined
java_method / godot_owner / runtime_proof joined
with "; ", the N1800/N2622 precedent); the merge
is idempotent and order preserving, so the
scripts run in draft order.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOWriteStatusProof'
OWNER = 'SourceTypeIOState.source_type_io_write_status_state'
TESTS = ['test_c08_type_io_write_status_registration', 'test_all_c08_type_io_write_status_input_evidence_is_exact', 'test_type_io_write_status_state', 'test_reference_graph_and_actual_c08_type_io_write_status']
SLICE_SOURCES = ['core/src/mindustry/io/TypeIO.java']
DECL = '    public static void writeStatus(Writes write, StatusEntry entry){'
BODY = '        write.s(entry.effect.id);'
EXACT_EXPRS = ['    public static void writeStatus(Writes write, StatusEntry entry){', '        write.s(entry.effect.id);', '        write.f(entry.time);', '        if(entry.effect.dynamic){', '            write.b(', '            (entry.damageMultiplier != 1f ?     (1 << 0) : 0) |', '            (entry.healthMultiplier != 1f ?     (1 << 1) : 0) |', '            (entry.speedMultiplier != 1f ?      (1 << 2) : 0) |', '            (entry.reloadMultiplier != 1f ?     (1 << 3) : 0) |', '            (entry.buildSpeedMultiplier != 1f ? (1 << 4) : 0) |', '            (entry.dragMultiplier != 1f ?       (1 << 5) : 0) |', '            (entry.armorOverride >= 0f ?        (1 << 6) : 0)', '            if(entry.damageMultiplier != 1f) write.f(entry.damageMultiplier);', '            if(entry.healthMultiplier != 1f) write.f(entry.healthMultiplier);', '            if(entry.speedMultiplier != 1f) write.f(entry.speedMultiplier);', '            if(entry.reloadMultiplier != 1f) write.f(entry.reloadMultiplier);', '            if(entry.buildSpeedMultiplier != 1f) write.f(entry.buildSpeedMultiplier);', '            if(entry.dragMultiplier != 1f) write.f(entry.dragMultiplier);', '            if(entry.armorOverride >= 0f) write.f(entry.armorOverride);', 'public class TypeIO{']
JAVA_METHOD = 'TypeIO.writeStatus(Writes, StatusEntry)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['TypeIO.writeStatus(Writes, StatusEntry) Windows Godot proof -- debt in GOAL.md section 5: the N2713 proof runs headless on Linux here and waits for a Windows Godot run.', 'TypeIO.writeStatus(Writes, StatusEntry) is CLEAN, verified at HEAD ba5e0d1f: java_method 0-hit in the ledger (whitespace-normalized, shorthand/raw forms checked), decl+body pair 0-hit in ledger exact_exprs, registry 0 `source_type_io_write_status_state` symbols, GD symbol 0-hit. No twin-register needed. The class line in EXACT_EXPRS is a generic literal shared by many slices -- not a twin (the pair decides).', 'Write-frame approval (C8-34 section 6.1): main thread approved the op-list descriptor frame on 2026-12-12 ~03:09 +07 for TypeIO write slots A1/A2/B1/C1. GD returns ordered [[kind, narrowed_value], ...] ops (kind b/s/i/f/str/bytes); Java narrowing replicated in GD via wrapi/float32 narrowing; no stream in GD. no null check: a null entry or null effect throws on entry.effect.id before any op, modeled as ops=[] plus throws=true. Otherwise short effect id then float time; only when effect.dynamic, a flag byte (bit per multiplier != 1f, bit 6 for armorOverride >= 0f) then the flagged floats in flag order. Boundaries are faithful: multiplier exactly 1f clears its bit, NaN sets it, armorOverride exactly 0f and -0.0 set bit 6. Effect id narrows to signed short; floats narrow to float32.', 'Bundled-slice note: this script registers ONLY TypeIO.writeStatus(Writes, StatusEntry); the other five N2713 methods merge into the same ledger entry via their own register scripts.', 'Canonical-only bundle: java_source io/TypeIO.java has no /type/, so no type mirror contract is created for N2713.']


def _merge_combined(existing, own):
    parts = [part for part in (existing or '').split('; ') if part]
    if own not in parts:
        parts.append(own)
    return '; '.join(parts)


def _merge_list(existing, own_items):
    merged = list(existing or [])
    for item in own_items:
        if item not in merged:
            merged.append(item)
    return merged


def definitions():
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'is_null': a('bool', '        write.s(entry.effect.id);', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): true models a null entry'),
        'effect_is_null': a('bool', '        write.s(entry.effect.id);', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): true models entry.effect == null'),
        'effect_id': a('int', '        write.s(entry.effect.id);', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): precomputed entry.effect.id'),
        'time': a('float', '        write.f(entry.time);', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): precomputed entry.time'),
        'dynamic': a('bool', '        if(entry.effect.dynamic){', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): precomputed entry.effect.dynamic'),
        'damage_multiplier': a('float', '            if(entry.damageMultiplier != 1f) write.f(entry.damageMultiplier);', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): precomputed entry.damageMultiplier'),
        'health_multiplier': a('float', '            if(entry.healthMultiplier != 1f) write.f(entry.healthMultiplier);', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): precomputed entry.healthMultiplier'),
        'speed_multiplier': a('float', '            if(entry.speedMultiplier != 1f) write.f(entry.speedMultiplier);', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): precomputed entry.speedMultiplier'),
        'reload_multiplier': a('float', '            if(entry.reloadMultiplier != 1f) write.f(entry.reloadMultiplier);', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): precomputed entry.reloadMultiplier'),
        'build_speed_multiplier': a('float', '            if(entry.buildSpeedMultiplier != 1f) write.f(entry.buildSpeedMultiplier);', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): precomputed entry.buildSpeedMultiplier'),
        'drag_multiplier': a('float', '            if(entry.dragMultiplier != 1f) write.f(entry.dragMultiplier);', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): precomputed entry.dragMultiplier'),
        'armor_override': a('float', '            if(entry.armorOverride >= 0f) write.f(entry.armorOverride);', 'Frame input for TypeIO.writeStatus(Writes, StatusEntry): precomputed entry.armorOverride'),
    }
    method_outputs = {
        'ops': a('Array', '        write.s(entry.effect.id);', 'Result of TypeIO.writeStatus(Writes, StatusEntry): ordered op-list descriptor [[kind, narrowed_value], ...] (kind b/s/i/f/str/bytes) of the write ops Java performs.'),
        'throws': a('bool', '        write.s(entry.effect.id);', 'Result of TypeIO.writeStatus(Writes, StatusEntry): true when the Java body throws (NullPointerException/ArrayIndexOutOfBounds) -- ops then holds the partial ops written before the throw.'),
    }
    return method_inputs, method_outputs


def verify():
    """Check every EXACT_EXPRS line and every input/output
    java_expr appears verbatim in its upstream source, without
    touching any SSOT JSON. Exit 0 when all are present."""
    upstream = {}
    for source in SLICE_SOURCES:
        upstream[source] = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
    missing = []
    for expr in EXACT_EXPRS:
        if not any(expr in text for text in upstream.values()):
            missing.append(expr)
    inputs_outputs = definitions()
    total = len(EXACT_EXPRS)
    for keys in inputs_outputs:
        total += len(keys)
        for field, meta in keys.items():
            source = meta['java_source']
            text = (ROOT / 'mindustry-upstream' / source).read_text(encoding='utf-8')
            if meta['java_expr'] not in text:
                missing.append('%s: %s' % (field, meta['java_expr']))
    if missing:
        for expr in missing:
            print('MISSING: %s' % expr)
        print('%d/%d exprs present' % (total - len(missing), total))
        return 1
    print('%d/%d exprs present' % (total, total))
    return 0


def main():
    symbols = {}
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2713', OWNER, 'source_type_io_write_status_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.writeStatus(Writes, StatusEntry) state from TypeIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.writeStatus(Writes, StatusEntry) state from TypeIO.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2713', {})
    source_symbols.upsert_source_slice(GODOT, 'N2713', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.io.TypeIO'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
        exact_exprs=_merge_list(existing.get('exact_exprs', []), EXACT_EXPRS),
        source_symbols=_merge_list(existing.get('source_symbols', []), all_names),
        tests=_merge_list(existing.get('tests', []), TESTS),
        runtime_proof=_merge_combined(existing.get('runtime_proof', ''), PROOF),
        deferred_exprs=_merge_list(existing.get('deferred_exprs', []), DEFERRED),
    ))

    source_symbols.upsert_source_symbols(GODOT, symbols)
    source_symbols.write_source_symbol_audit_report(GODOT)
    manifest = json.loads((GODOT / 'src/generated/source_ssot_modules.json').read_text(encoding='utf-8'))
    modules = manifest['modules']
    new_owners = {definition[1] for definition in entries}
    for name, module in modules.items():
        if module.get('canonical_module') == 'api_contracts':
            selected = source_ssot.build_extension_shard(GODOT, name)[module['root_key']]
            if new_owners.intersection(selected):
                optional = module.setdefault('optional_mirror_fields', [])
                if 'return_type' not in optional:
                    optional.append('return_type')
    source_ssot.write_registered_json(GODOT, 'module_manifest', manifest)
    for canonical in ['slice_ledger', 'api_contracts', 'state_schema', 'registry', 'audit_report', 'module_manifest']:
        for name, module in modules.items():
            if module.get('canonical_module') == canonical:
                source_ssot.write_registered_json(GODOT, name, source_ssot.build_extension_shard(GODOT, name))


if __name__ == '__main__':
    if '--verify' in sys.argv:
        sys.exit(verify())
    main()
