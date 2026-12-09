"""Register Sector.name() (N2627, bundled).

Sector.name() (Sector.java:153-162) is the first of the six
bundled methods of N2627 (batch C8-30, C8-28 SLOT-B6, Tier B,
draft section 2 -- the whole mixed-singles bundle bundles
into 1 slice number: same frame style, mirror java_source;
N2627 ports Sector.name + Planet.getLastSector +
World.getQuadBounds + PayloadSeq.contains(Seq) +
ModMeta.getMinMajor + ModListing.toString):
    public String name(){
        if(preset != null && info.name == null && (preset.requireUnlock || preset.showHidden)){
            return preset.localizedName;
        }
        //single-sector "planets" use their own name for the sector name.
        if(info.name == null && planet.sectors.size == 1){
            return planet.localizedName;
        }
        return info.name == null ? id + "" : info.name;
    }
on `public class Sector` (Sector.java:23). Three branches in
Java order: the preset branch wins when the info has no name
and the preset requires unlock or is hidden; a single-sector
planet lends its own name; otherwise the info name, or the id
as a string when the info has no name. Eight precomputed
inputs (the C8-25 G3 frame); the info name is Variant
(nullable String).

Bundled-slice note: this script registers ONLY
the Sector name. The other five methods have
their own register scripts and merge into the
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
SECTOR = 'core/src/mindustry/type/Sector.java'
PROOF = '/root/C08SectorNameProof'
SOURCE_SECTOR_NAME_STATE_OWNER = 'SourceContentRegistryRuntimeState.source_sector_name_state'
TESTS = ['test_c08_sector_name_registration', 'test_all_c08_sector_name_input_evidence_is_exact', 'test_sector_name_state', 'test_reference_graph_and_actual_c08_sector_name']
# The slice sources the N2627 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/Sector.java',
]
EXACT_EXPRS = [
    '    public String name(){',
    '        if(preset != null && info.name == null && (preset.requireUnlock || preset.showHidden)){',
    '            return preset.localizedName;',
    '        if(info.name == null && planet.sectors.size == 1){',
    '            return planet.localizedName;',
    '        return info.name == null ? id + "" : info.name;',
    'public class Sector{',
]
JAVA_METHOD = 'Sector.name()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Sector.name() Windows Godot proof -- debt in GOAL.md section 5: the N2627 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Sector.name() is CLEAN, verified by the main thread (2026-12-08), no twin-register needed: java_method `Sector.name()` is 0-hit (whitespace-normalized), the decl+return pairs are 0-hit in ledger exact_exprs, and the registry has 0 `source_sector_name_state` symbols before this slice. No GD function names a sector yet.',
    'The other five N2627 methods (Planet.getLastSector(), World.getQuadBounds(Rect), PayloadSeq.contains(Seq), ModMeta.getMinMajor(), ModListing.toString()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Sector name.',
    'The frame carries eight precomputed inputs (the C8-25 G3 frame): the preset presence, the info name (Variant, null when the info has no name), the preset requireUnlock/showHidden flags, the preset localized name, the planet sector count, the planet localized name and the sector id. Branch order is the Java order -- the preset branch is checked before the single-sector branch, and the info-name check comes last; the final return is a Java ternary, ported as the lazy GD ternary.',
    'Sector.setName(String) is NOT ported here (a setter with a live side effect on info.name, Sector.java:164) and this slice holds no claim on it.',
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

    sector_name_inputs = {
        'preset_present': a('bool', '        if(preset != null && info.name == null && (preset.requireUnlock || preset.showHidden)){', 'Whether the sector has a preset (Sector.java:154, `preset != null`): the preset presence, precomputed -- the live SectorPreset is never carried into the frame.'),
        'info_name': a('Variant', '        return info.name == null ? id + "" : info.name;', 'The info name (Sector.java:162, `info.name`): the sector info name String, or null when the info has no name -- Variant because it may be null.'),
        'preset_require_unlock': a('bool', '        if(preset != null && info.name == null && (preset.requireUnlock || preset.showHidden)){', 'Whether the preset requires unlock (Sector.java:154, `preset.requireUnlock`): precomputed from the preset.'),
        'preset_show_hidden': a('bool', '        if(preset != null && info.name == null && (preset.requireUnlock || preset.showHidden)){', 'Whether the preset is shown hidden (Sector.java:154, `preset.showHidden`): precomputed from the preset.'),
        'preset_localized_name': a('String', '            return preset.localizedName;', 'The preset localized name (Sector.java:155, `preset.localizedName`): returned by the preset branch, precomputed.'),
        'planet_sectors_size': a('int', '        if(info.name == null && planet.sectors.size == 1){', 'The number of sectors on the planet (Sector.java:158, `planet.sectors.size`): the planet sector count, precomputed -- the live sectors Seq is never carried into the frame.'),
        'planet_localized_name': a('String', '            return planet.localizedName;', 'The planet localized name (Sector.java:159, `planet.localizedName`): returned by the single-sector branch, precomputed.'),
        'id': a('int', '        return info.name == null ? id + "" : info.name;', 'The sector id (Sector.java:162, `id`): the fallback name when the info has no name, rendered as a string -- a real int.'),
    }
    sector_name_outputs = {
        'name': a('String', '        return info.name == null ? id + "" : info.name;', 'The sector name (Sector.java:153-162): the preset localized name, the planet localized name, the info name, or the id as a string -- a real String (TYPE_STRING).'),
    }
    return sector_name_inputs, sector_name_outputs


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
    sector_name_inputs, sector_name_outputs = definitions()

    entries = [
        ('N2627', SOURCE_SECTOR_NAME_STATE_OWNER, 'source_sector_name_state', SECTOR, 'mindustry.type.Sector', JAVA_METHOD, sector_name_inputs, sector_name_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Sector.name() state from Sector.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Sector.name() state from Sector.java.'))
        all_names.extend(names)

    # The N2627 ledger entry is shared by the six bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2627', {})
    source_symbols.upsert_source_slice(GODOT, 'N2627', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), SECTOR),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Sector'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SOURCE_SECTOR_NAME_STATE_OWNER),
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
