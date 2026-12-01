"""Register ContentLoader.getBy(ContentType) (N2558).

ContentLoader.getBy(ContentType)
(ContentLoader.java:261-263) is one slice (batch
C8-11 SLOT-B, the second Phase-2 batch after C8-10):
a pure passthrough on the frame -- contentMap is an
array indexed by ContentType.ordinal(), each entry
the Seq of content identifiers for that type (the
whole class ContentLoader is 0-hit in the ledger
for this method, so this slice is CLEAN -- no
twin-register, no deferred reserves it).

Traps, all pinned by the proof (draft C8-11 §2):
(a) NO bounds-check on the ordinal -- an ordinal
outside the array is a Java ArrayIndexOutOfBounds,
not null; the proof pins only valid ordinals and
records the limit; (b) the Seq itself is returned
-- the reference, not a copy -- so the frame
returns the input Array as-is (the proof pins the
alias: mutating the returned Array mutates the
frame entry); (c) contentMap[type] is never null in
practice (the ctor allocates every ordinal) but
the frame still takes the Array as a precomputed
input.

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493
precedent), placed after
source_content_loader_get_by_id_state (N2551) by
Java order (242 < 261). One slice source:
ContentLoader.java. This slice unlocks the 11
plural utilities (blocks(), items(), liquids(),
bullets(), statusEffects(), sectors(), units(),
planets(), weathers(), unitStances(),
unitCommands()) -- they delegate into getBy and
are NOT bundled into this slice.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
CONTENT_LOADER = 'core/src/mindustry/core/ContentLoader.java'
PROOF = '/root/C08ContentLoaderGetByProof'
GET_BY_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_get_by_state'
TESTS = ['test_c08_content_loader_get_by_registration', 'test_all_c08_content_loader_get_by_input_evidence_is_exact', 'test_content_loader_get_by_state', 'test_reference_graph_and_actual_c08_content_loader_get_by']
# The slice source the N2558 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public <T extends Content> Seq<T> getBy(ContentType type){',
    '        return (Seq<T>)contentMap[type.ordinal()];',
    '    }',
]
JAVA_METHOD = 'ContentLoader.getBy(ContentType)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'No bounds-check on the ordinal (ContentLoader.java:262): `return (Seq<T>)contentMap[type.ordinal()];` -- an ordinal outside the array is a Java ArrayIndexOutOfBounds, NOT null; the GD function keeps no guard, pinned by the proof (only valid ordinals are driven, and the limit is recorded here).',
    'Passthrough of the Seq reference (ContentLoader.java:262): `return (Seq<T>)contentMap[type.ordinal()];` -- Java returns the Seq itself, not a copy; the frame returns the input Array as-is, pinned by the proof (appending to the returned Array grows the frame entry too -- the alias, not a duplicate).',
    'contentMap slot never null in practice (ContentLoader.java:29): `private Seq<Content>[] contentMap = new Seq[ContentType.all.length];` -- the ctor allocates every ordinal, so contentMap[type] is a live Seq; the frame still takes the Array as a precomputed input, pinned by the proof (every ordinal driven has a live entry, including the empty Seq of an unused type).',
    'Ordinal order is the ContentType declaration order (ctype/ContentType.java: item=0, block=1, bullet=3, liquid=4, unit=6, team=15 -- with mech_UNUSED=2, status=5, weather=7, sector=9, planet=13, unitCommand=16, unitStance=17) -- ordinals are passed here as a plain int, never inferred. The GD function keeps the ordinal as the index, pinned by the proof (item/block/liquid/unit ordinals each return their own Seq).',
    'ContentLoader.getBy(ContentType) Windows Godot proof -- debt in GOAL.md section 5: the N2558 proof runs headless on Linux here and waits for a Windows Godot run.',
]

ORDINAL_COND = '        return (Seq<T>)contentMap[type.ordinal()];'


def definitions():
    def a(typ, expr, rule, source=CONTENT_LOADER, **extra):
        return backed(typ, source, expr, rule, **extra)

    get_by_inputs = {
        'type_ordinal': a('int', ORDINAL_COND, 'The ContentType ordinal selecting the content list (ContentLoader.java:262, `type.ordinal()` indexes contentMap; ordinals follow the ContentType declaration order in ctype/ContentType.java -- item=0, block=1, bullet=3, liquid=4, unit=6, team=15 -- and are passed here as a plain int, never inferred).'),
        'content_map': a('Array', ORDINAL_COND, 'The full contentMap (ContentLoader.java:29, `private Seq<Content>[] contentMap`, indexed by ContentType.ordinal()); each entry is an Array of content identifiers (strings) for that type, in id order -- the frame model of the per-type Seq.'),
    }
    get_by_outputs = {
        'contents': a('Array', ORDINAL_COND, 'The Seq for the selected type (ContentLoader.java:261-263, the whole method: the Array of content identifiers for that type, in id order -- the Seq itself, returned by reference, not a copy).'),
    }
    return get_by_inputs, get_by_outputs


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
    get_by_inputs, get_by_outputs = definitions()

    entries = [
        ('N2558', GET_BY_OWNER, 'source_content_loader_get_by_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, get_by_inputs, get_by_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.getBy(ContentType) state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.getBy(ContentType) state from ContentLoader.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2558'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2558', dict(status='done', java_source=CONTENT_LOADER, java_class='mindustry.core.ContentLoader', java_method=JAVA_METHOD, godot_owner=GET_BY_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2558'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
