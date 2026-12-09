"""Register TypeIO.readStatus(Reads) (N2653, bundled).

TypeIO.readStatus(Reads) (TypeIO.java:944-964) is one
of the six bundled TypeIO composite decodes of
N2653 (batch C8-35 SLOT-B2, Tier B):
    public static StatusEntry readStatus(Reads read){
        short id = read.s();
        float time = read.f();

        StatusEntry result = new StatusEntry().set(content.getByID(ContentType.status, id), time);

        if(result.effect.dynamic){
            //read flags that store which fields are set
            int flags = read.ub();

            if((flags & (1 << 0)) != 0) result.damageMultiplier = read.f();
            if((flags & (1 << 1)) != 0) result.healthMultiplier = read.f();
            if((flags & (1 << 2)) != 0) result.speedMultiplier = read.f();
            if((flags & (1 << 3)) != 0) result.reloadMultiplier = read.f();
            if((flags & (1 << 4)) != 0) result.buildSpeedMultiplier = read.f();
            if((flags & (1 << 5)) != 0) result.dragMultiplier = read.f();
            if((flags & (1 << 6)) != 0) result.armorOverride = read.f();
        }

        return result;
    }
on `public class TypeIO` (TypeIO.java:39). Frame:
the GD function receives the resolved status name
(the A1 readContent callee -- content.getByID
(ContentType.status, id)), the time, the dynamic
flag, the flags byte, and the seven multiplier
values the stream would have produced in flag
order, all precomputed -- there is no stream in
GD. GD applies a multiplier only when the effect
is dynamic AND its flag bit is set; otherwise the
StatusEntry default (1.0, armor -1.0 --
StatusEntry.java:12). New GD home:
SourceTypeIOState.gd (canonical-only -- TypeIO
lives in io/, nothing mirrors into the type JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 1452548b (2026-12-09)
that the java_method is 0-hit in the ledger
(whitespace-normalized, `(` terminator),
the decl+return pair is 0-hit in every slice's
exact_exprs, the registry has 0
`source_type_io_read_status_state` symbols
and the GD symbol is 0-hit before this slice.

Bundled-slice note: this script registers ONLY
TypeIO.readStatus(Reads). The other five methods
of the bundle have their own register scripts and
merge into the SAME N2653 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N2585 precedent); the merge is idempotent
and order preserving, so the scripts run in
bundle order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/io/TypeIO.java'
PROOF = '/root/C08TypeIOReadStatusProof'
OWNER = 'SourceTypeIOState.source_type_io_read_status_state'
TESTS = ['test_c08_type_io_read_status_registration', 'test_all_c08_type_io_read_status_input_evidence_is_exact', 'test_type_io_read_status_state', 'test_reference_graph_and_actual_c08_type_io_read_status']
# The slice sources the N2653 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/io/TypeIO.java',
]
DECL = '    public static StatusEntry readStatus(Reads read){'
FORMULA = '        return result;'
EXACT_EXPRS = ['    public static StatusEntry readStatus(Reads read){', '        short id = read.s();', '        float time = read.f();', '            if((flags & (1 << 0)) != 0) result.damageMultiplier = read.f();', '        return result;', 'public class TypeIO{']
JAVA_METHOD = 'TypeIO.readStatus(Reads)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'TypeIO.readStatus(Reads) Windows Godot proof -- debt in GOAL.md section 5: the N2653 proof runs headless on Linux here and waits for a Windows Godot run.',
    'TypeIO.readStatus(Reads) is CLEAN, verified by the main thread (2026-12-09, HEAD 1452548b): java_method 0-hit (whitespace-normalized, `(` terminator), the decl+return pair 0-hit in ledger exact_exprs, the registry has 0 `source_type_io_read_status_state` symbols before this slice, and the GD symbol is 0-hit. No twin-register needed. The closing `    }` and the class line in EXACT_EXPRS are generic literals shared by many slices -- not twins (the pair decides, the N2493 precedent).',
    'Frame (C8-30 SLOT-B2): The frame supplies the resolved status name as `effect_name` (the A1 readContent callee), `time`, the `dynamic` flag, the `flags` byte, and the seven multiplier values in flag order (damage, health, speed, reload, buildSpeed, drag, armorOverride -- precomputed; there is no stream in GD). GD applies a multiplier only when the effect is dynamic AND its flag bit is set; otherwise the StatusEntry default: 1.0 for the six multipliers, -1.0 for armorOverride (StatusEntry.java:12). When the effect is not dynamic the flags byte is never read, so the multiplier inputs are ignored.',
    'Bundled-slice note: this script registers ONLY TypeIO.readStatus(Reads). The other five TypeIO composite decodes of the N2653 bundle have their own register scripts and merge into the SAME N2653 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'The effect lookup is content.getByID(ContentType.status, id) -- the A1 readContent callee (N2650); this slice does not re-port content lookup. The write side writeStatus (TypeIO.java:915-941) is a different method and is NOT ported here.',
]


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
        'effect_name': a('Variant', FORMULA, 'The status name the frame resolved from content.getByID(ContentType.status, id) (TypeIO.java:948) -- the A1 readContent callee.'),
        'time': a('float', FORMULA, 'The already-read float the Reads stream produced (TypeIO.java:945): the status time.'),
        'dynamic': a('bool', FORMULA, 'Whether the resolved effect is dynamic (TypeIO.java:950): only dynamic effects read the flags byte.'),
        'flags': a('int', FORMULA, 'The already-read unsigned byte the Reads stream produced (TypeIO.java:952): which multiplier fields are set.'),
        'damage_multiplier': a('float', FORMULA, 'The damageMultiplier value the stream would produce when flag bit 0 is set (TypeIO.java:954).'),
        'health_multiplier': a('float', FORMULA, 'The healthMultiplier value the stream would produce when flag bit 1 is set (TypeIO.java:955).'),
        'speed_multiplier': a('float', FORMULA, 'The speedMultiplier value the stream would produce when flag bit 2 is set (TypeIO.java:956).'),
        'reload_multiplier': a('float', FORMULA, 'The reloadMultiplier value the stream would produce when flag bit 3 is set (TypeIO.java:957).'),
        'build_speed_multiplier': a('float', FORMULA, 'The buildSpeedMultiplier value the stream would produce when flag bit 4 is set (TypeIO.java:958).'),
        'drag_multiplier': a('float', FORMULA, 'The dragMultiplier value the stream would produce when flag bit 5 is set (TypeIO.java:959).'),
        'armor_override': a('float', FORMULA, 'The armorOverride value the stream would produce when flag bit 6 is set (TypeIO.java:960).')
    }
    method_outputs = {
        'effect': a('Variant', FORMULA, 'The status effect (TypeIO.java:948).'),
        'time': a('float', FORMULA, 'The status time (TypeIO.java:945).'),
        'damage_multiplier': a('float', FORMULA, 'The damageMultiplier: the stream value when dynamic and flag bit 0 is set, else the 1.0 default (TypeIO.java:954, StatusEntry.java:12).'),
        'health_multiplier': a('float', FORMULA, 'The healthMultiplier: the stream value when dynamic and flag bit 1 is set, else the 1.0 default (TypeIO.java:955, StatusEntry.java:12).'),
        'speed_multiplier': a('float', FORMULA, 'The speedMultiplier: the stream value when dynamic and flag bit 2 is set, else the 1.0 default (TypeIO.java:956, StatusEntry.java:12).'),
        'reload_multiplier': a('float', FORMULA, 'The reloadMultiplier: the stream value when dynamic and flag bit 3 is set, else the 1.0 default (TypeIO.java:957, StatusEntry.java:12).'),
        'build_speed_multiplier': a('float', FORMULA, 'The buildSpeedMultiplier: the stream value when dynamic and flag bit 4 is set, else the 1.0 default (TypeIO.java:958, StatusEntry.java:12).'),
        'drag_multiplier': a('float', FORMULA, 'The dragMultiplier: the stream value when dynamic and flag bit 5 is set, else the 1.0 default (TypeIO.java:959, StatusEntry.java:12).'),
        'armor_override': a('float', FORMULA, 'The armorOverride: the stream value when dynamic and flag bit 6 is set, else the -1.0 default (TypeIO.java:960, StatusEntry.java:12).')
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
        ('N2653', OWNER, 'source_type_io_read_status_state', JAVA_FILE, 'mindustry.io.TypeIO', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed TypeIO.readStatus(Reads) state from TypeIO.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed TypeIO.readStatus(Reads) state from TypeIO.java.'))
        all_names.extend(names)

    # The N2653 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2653', {})
    source_symbols.upsert_source_slice(GODOT, 'N2653', dict(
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
