"""Register Planet.getLastSector() (N2627, bundled).

Planet.getLastSector() (Planet.java:312-317) is the second
of the six bundled methods of N2627 (batch C8-30, C8-28
SLOT-B6, Tier B, draft section 2 -- the whole
mixed-singles bundle bundles into 1 slice number: same
frame style, mirror java_source; N2627 ports Sector.name
+ Planet.getLastSector + World.getQuadBounds +
PayloadSeq.contains(Seq) + ModMeta.getMinMajor +
ModListing.toString):
    public @Nullable Sector getLastSector(){
        if(sectors.isEmpty()){
            return null;
        }
        return sectors.get(Math.min(Core.settings.getInt(name + "-last-sector", startSector), sectors.size - 1));
    }
on `public class Planet extends UnlockableContent`
(Planet.java:31). The frame returns the INDEX of the last
sector (the frame model of the Sector, as in
getStartSector), or null when there are no sectors; the
stored setting arrives precomputed (present + value,
defaulting to startSector) -- the live Core.settings
map is never read from GD.

Bundled-slice note: this script registers ONLY
the Planet getLastSector. The other five methods
have their own register scripts and merge into the
SAME N2627 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in draft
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
PLANET = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08PlanetGetLastSectorProof'
SOURCE_PLANET_GET_LAST_SECTOR_STATE_OWNER = 'SourceContentRegistryRuntimeState.source_planet_get_last_sector_state'
TESTS = ['test_c08_planet_get_last_sector_registration', 'test_all_c08_planet_get_last_sector_input_evidence_is_exact', 'test_planet_get_last_sector_state', 'test_reference_graph_and_actual_c08_planet_get_last_sector']
# The slice sources the N2627 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/Planet.java',
]
FORMULA = '        return sectors.get(Math.min(Core.settings.getInt(name + "-last-sector", startSector), sectors.size - 1));'
EXACT_EXPRS = [
    '    public @Nullable Sector getLastSector(){',
    '        if(sectors.isEmpty()){',
    '            return null;',
    FORMULA,
    'public class Planet extends UnlockableContent{',
]
JAVA_METHOD = 'Planet.getLastSector()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Planet.getLastSector() Windows Godot proof -- debt in GOAL.md section 5: the N2627 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Planet.getLastSector() is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `Planet.getLastSector()` is 0-hit (whitespace-normalized), the decl+return pairs are 0-hit in ledger exact_exprs, and the registry has 0 `source_planet_get_last_sector_state` symbols before this slice. No GD function returns a last sector yet.',
    'The other five N2627 methods (Sector.name(), World.getQuadBounds(Rect), PayloadSeq.contains(Seq), ModMeta.getMinMajor(), ModListing.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Planet getLastSector.',
    'The frame returns the INDEX of the last sector (the frame model of the Sector, as in getStartSector), not a live Sector; the stored setting arrives precomputed (present + value, defaulting to startSector) -- the live Core.settings map is never read from GD. The empty branch returns null (TYPE_NIL), never a sentinel index, and the stored value is clamped to sectors.size - 1.',
    'Planet.setLastSector(Sector) is NOT ported here (a setter writing Core.settings, Planet.java:319) and this slice holds no claim on it.',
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
    def a(typ, expr, rule, source=PLANET, **extra):
        return backed(typ, source, expr, rule, **extra)

    planet_get_last_sector_inputs = {
        'sectors_size': a('int', '        if(sectors.isEmpty()){', 'The number of sectors on the planet (Planet.java:313, `sectors.isEmpty()`): the sector count, precomputed -- the live sectors Seq is never carried into the frame.'),
        'stored_present': a('bool', FORMULA, 'Whether a last-sector setting is stored (Planet.java:316, `Core.settings.getInt(name + "-last-sector", startSector)`): the stored-setting presence, precomputed -- the live Core.settings map is never read from GD.'),
        'stored_value': a('int', FORMULA, 'The stored last-sector index (Planet.java:316, `Core.settings.getInt(name + "-last-sector", startSector)`): the stored value when present, precomputed -- clamped to sectors.size - 1 by the GD function.'),
        'start_sector': a('int', FORMULA, 'The start sector index (Planet.java:316, `startSector`): the default when no setting is stored -- the field startSector (Planet.java:95), precomputed.'),
    }
    planet_get_last_sector_outputs = {
        'last_sector': a('Variant', FORMULA, 'The last sector of this planet (Planet.java:312-317): the index of the last sector, or null when the planet has no sectors -- an int index or null (TYPE_NIL), never a live Sector.'),
    }
    return planet_get_last_sector_inputs, planet_get_last_sector_outputs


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
    planet_get_last_sector_inputs, planet_get_last_sector_outputs = definitions()

    entries = [
        ('N2627', SOURCE_PLANET_GET_LAST_SECTOR_STATE_OWNER, 'source_planet_get_last_sector_state', PLANET, 'mindustry.type.Planet', JAVA_METHOD, planet_get_last_sector_inputs, planet_get_last_sector_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Planet.getLastSector() state from Planet.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Planet.getLastSector() state from Planet.java.'))
        all_names.extend(names)

    # The N2627 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2627', {})
    source_symbols.upsert_source_slice(GODOT, 'N2627', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), PLANET),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Planet'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SOURCE_PLANET_GET_LAST_SECTOR_STATE_OWNER),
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
