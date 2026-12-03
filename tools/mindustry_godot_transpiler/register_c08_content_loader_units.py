"""Register ContentLoader.units() (N2575).

ContentLoader.units()
(ContentLoader.java:344-346) is one slice (batch
C8-17 SLOT-A): a pure delegate into getBy (N2558)
with the type ordinal fixed to 6 (unit) --
`return getBy(ContentType.unit);` -- no logic
copied, no bounds-check, the Seq itself is
returned (the reference, not a copy). The whole
class ContentLoader is 0-hit in the ledger for
this method, so this slice is CLEAN -- no
twin-register, no deferred reserves it.

Traps, all pinned by the proof (draft C8-17 §1):
(a) the delegate fixes the ordinal to 6 -- the
function takes no ordinal, it always returns the
unit Seq (the proof pins that the result equals
getBy(6, map) and differs from getBy(9, map));
(b) element order is id order -- the Seq is
indexed by content id (the getBy passthrough,
N2558), so the first element is the id-0 unit
type (the proof pins contents[0] == "dagger",
UnitTypes.java:99, and the full order);
(c) the returned Seq is the reference, not a
copy -- the frame returns the input Array as-is
(the proof pins the alias: mutating the returned
Array mutates the frame entry); (d) units()
returns a Seq<UnitType>, not a single UnitType --
unlike unit(int) (N2563) which returns one
UnitType by id.

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493
precedent), placed after
source_content_loader_sector_state (N2570) and
before source_content_loader_unit_int_state
(N2563) by Java order (340 < 344 < 348). One
slice source: ContentLoader.java. This slice is
the fourth plural-getBy delegate (after blocks()
N2566, statusEffects() N2569 and sectors()
N2572); it closes the unit family on the Seq
side (units() Seq + unit(int) single, N2563).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
CONTENT_LOADER = 'core/src/mindustry/core/ContentLoader.java'
PROOF = '/root/C08ContentLoaderUnitsProof'
UNITS_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_units_state'
TESTS = ['test_c08_content_loader_units_registration', 'test_all_c08_content_loader_units_input_evidence_is_exact', 'test_content_loader_units_state', 'test_reference_graph_and_actual_c08_content_loader_units']
# The slice source the N2575 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public Seq<UnitType> units(){',
    '        return getBy(ContentType.unit);',
    '    }',
]
JAVA_METHOD = 'ContentLoader.units()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'No bounds-check on the ordinal (ContentLoader.java:345): `return getBy(ContentType.unit);` -- getBy returns contentMap[type.ordinal()] with no guard (an ordinal outside the array is a Java ArrayIndexOutOfBounds, NOT null); the delegate fixes the ordinal to 6 (unit), so only the unit Seq is ever read, pinned by the proof (the result equals getBy(6, map) and differs from getBy(9, map)).',
    'Passthrough of the Seq reference (ContentLoader.java:345): `return getBy(ContentType.unit);` -- Java returns the Seq itself, not a copy; the frame returns the input Array as-is, pinned by the proof (appending to the returned Array grows the frame entry too -- the alias, not a duplicate).',
    'Element order is id order (ContentLoader.java:345, UnitTypes.java:99): the Seq is indexed by content id, so the first element of the Seq is the id-0 unit type "dagger" (the first UnitType declared in UnitTypes.load()); the proof pins contents[0] and the full element order against a synthetic frame.',
    'units() returns a Seq<UnitType>, not a single UnitType (ContentLoader.java:344-346): `public Seq<UnitType> units(){ return getBy(ContentType.unit); }` -- unlike unit(int) (N2563), which returns one UnitType by id; the proof pins the result is an Array with more than one element.',
    'ContentLoader.units() Windows Godot proof -- debt in GOAL.md section 5: the N2575 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DELEGATE_COND = '        return getBy(ContentType.unit);'


def definitions():
    def a(typ, expr, rule, source=CONTENT_LOADER, **extra):
        return backed(typ, source, expr, rule, **extra)

    units_inputs = {
        'content_map': a('Array', DELEGATE_COND, 'The full contentMap (ContentLoader.java:29, `private Seq<Content>[] contentMap`, indexed by ContentType.ordinal()); each entry is an Array of content identifiers (strings) for that type, in id order -- the frame model of the per-type Seq. The delegate reads only the unit entry (ordinal 6).'),
    }
    units_outputs = {
        'contents': a('Array', DELEGATE_COND, 'The Seq of unit types (ContentLoader.java:344-346, the whole method: the Array of unit identifiers, in id order -- the Seq itself, returned by reference, not a copy).'),
    }
    return units_inputs, units_outputs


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
    units_inputs, units_outputs = definitions()

    entries = [
        ('N2575', UNITS_OWNER, 'source_content_loader_units_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, units_inputs, units_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.units() state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.units() state from ContentLoader.java.'))
        all_names.extend(names)

    by_slice = {}
    by_slice['N2575'] = all_names
    source_symbols.upsert_source_slice(GODOT, 'N2575', dict(status='done', java_source=CONTENT_LOADER, java_class='mindustry.core.ContentLoader', java_method=JAVA_METHOD, godot_owner=UNITS_OWNER, exact_exprs=EXACT_EXPRS, source_symbols=by_slice['N2575'], tests=TESTS, runtime_proof=PROOF, deferred_exprs=DEFERRED))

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
