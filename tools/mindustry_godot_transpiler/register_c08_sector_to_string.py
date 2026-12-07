"""Register Sector.toString() (N2608, bundled).

Sector.toString() (Sector.java:249-251) is one of
the eight bundled methods of N2608 (batch C8-26
SLOT-A3, Tier A, plan doc §7.3 -- the whole
Planet/Sector/UnitType leftovers bundle bundles into
1 slice number: same GD home, same frame; N2608 ports
getStartSector + getLightNormal + getLight + getSize
+ toString + project + needsBodyOutline +
shieldColor):
    public String toString(){
        return planet.name + "#" + id + " (" + name() + ")";
    }
on `public class Sector` (Sector.java:23). A pure
string join on three precomputed values: the planet
name, the sector id (field `id`, Sector.java:30)
and the sector name as returned by name() -- name()
itself is ported separately in B6, this slice only
takes its precomputed result. Three input symbols
(planet_name + id + sector_name) + one result
symbol (to_string).

NOT a twin-register: the distinctive body
literal `return planet.name + "#" + id + " (" + name() + ")";`
paired with the decl `public String toString(){`
is 0-hit in ledger exact_exprs (main-thread verified).
One slice source for the method itself: Sector.java.

Bundled-slice note: this script registers ONLY
the Sector toString. The other seven methods
have their own register scripts and merge into the
SAME N2608 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in Java
order and any single run leaves the entry
coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
SECTOR = 'core/src/mindustry/type/Sector.java'
PROOF = '/root/C08SectorToStringProof'
TO_STRING_OWNER = 'SourceContentRegistryRuntimeState.source_sector_to_string_state'
TESTS = ['test_c08_sector_to_string_registration', 'test_all_c08_sector_to_string_input_evidence_is_exact', 'test_sector_to_string_state', 'test_reference_graph_and_actual_c08_sector_to_string']
# The 1 slice source the N2608 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/Sector.java',
]
FORMULA = '        return planet.name + "#" + id + " (" + name() + ")";'
EXACT_EXPRS = [
    '    public String toString(){',
    FORMULA,
    'public class Sector{',
]
JAVA_METHOD = 'Sector.toString()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Sector.toString() Windows Godot proof -- debt in GOAL.md section 5: the N2608 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Sector.toString() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `Sector.toString()` is 0-hit (whitespace-normalized), the decl+return pair (`public String toString(){` + `return planet.name + "#" + id + " (" + name() + ")";`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_sector_to_string` symbols before this slice. No GD function computes the Sector toString yet.',
    'The other seven Planet/Sector/UnitType methods of the N2608 bundle (Planet.getStartSector(), Planet.getLightNormal(), Sector.getLight(), Sector.getSize(), SectorRect.project(float, float), UnitType.needsBodyOutline(), UnitType.shieldColor(Unit)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Sector toString.',
    'The frame carries the planet name (`planet.name`, field `planet` Sector.java:28), the sector id (field `id`, Sector.java:30, `public final int id;`) and the sector name as returned by name() -- all precomputed. name() itself is ported separately in B6 (Sector.name); this slice only takes its precomputed result and holds no claim on name(). The proof pins the exact join shape "planetName#id (sectorName)".',
    'Sector.name() is NOT ported here (B6 port) and this slice holds no claim on it.',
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
    def a(typ, expr, rule, source=SECTOR, **extra):
        return backed(typ, source, expr, rule, **extra)

    to_string_inputs = {
        'planet_name': a('String', 'planet.name', 'The planet name (Sector.java:249-251, `planet.name` in the return line; field `planet`, Sector.java:28, `public final Planet planet;`): the name of the sector\'s planet, precomputed as a String.'),
        'id': a('int', '    public final int id;', 'The sector id (Sector.java:30, `public final int id;`): the sector\'s id, precomputed as a real int -- rendered decimal with str(id), never hex.'),
        'sector_name': a('String', ' (" + name() + ")"', 'The sector name (Sector.java:249-251, `name()` in the return line): the name as returned by name(), precomputed as a String -- name() itself is ported separately in B6, this slice only takes its result.'),
    }
    to_string_outputs = {
        'to_string': a('String', FORMULA, 'The string form of this sector (Sector.java:249-251, `return planet.name + "#" + id + " (" + name() + ")";`): "planetName#id (sectorName)" -- the exact Java join shape.'),
    }
    return to_string_inputs, to_string_outputs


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
    to_string_inputs, to_string_outputs = definitions()

    entries = [
        ('N2608', TO_STRING_OWNER, 'source_sector_to_string_state', SECTOR, 'mindustry.type.Sector', JAVA_METHOD, to_string_inputs, to_string_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            # Zero params: skip the input schema entirely (the
            # N2486/N2422 precedent) -- an empty keys object fails
            # state-schema validation.
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Sector.toString() state from Sector.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Sector.toString() state from Sector.java.'))
        all_names.extend(names)

    # The N2608 ledger entry is shared by the eight bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2608', {})
    source_symbols.upsert_source_slice(GODOT, 'N2608', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), SECTOR),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Sector'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), TO_STRING_OWNER),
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
