"""Register Sector.allowLaunchSchematics() (N2604, bundled).

Sector.allowLaunchSchematics() (Sector.java:93-95)
is one of the three bundled methods of N2604
(batch C8-25 BACKUP-D, plan doc §7.3 -- the whole
Sector trio bundles into 1 slice number: same GD
home, same frame; N2604 ports
allowLaunchSchematics + allowLaunchLoadout +
hasSave):
    public boolean allowLaunchSchematics(){
        return (preset != null && preset.overrideLaunchDefaults) ? preset.allowLaunchSchematics : planet.allowLaunchSchematics;
    }
on `public class Sector` (Sector.java:23). A pure
branch on precomputed bools: the preset value
(SectorPreset.allowLaunchSchematics,
SectorPreset.java:35) applies exactly when a
preset is present (field `preset`, @Nullable,
Sector.java:33) AND the preset overrides launch
defaults (SectorPreset.overrideLaunchDefaults,
SectorPreset.java:33); otherwise the planet value
(Planet.allowLaunchSchematics, Planet.java:115).
Four input symbols (all bool) + one result symbol
(allow_launch_schematics).

NOT a twin-register: the distinctive body literal
is 0-hit in ledger exact_exprs (main-thread
verified). The generic signature line
`public boolean allowLaunchSchematics(){` is not
quoted by any other slice. One slice source for
the method itself: Sector.java (the input field
evidence lives in SectorPreset.java and
Planet.java).

Bundled-slice note: this script registers ONLY
the Sector allowLaunchSchematics. The other two
methods (allowLaunchLoadout, hasSave) have their
own register scripts and merge into the SAME
N2604 ledger entry (combined java_method /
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
SECTOR_PRESET = 'core/src/mindustry/type/SectorPreset.java'
PLANET = 'core/src/mindustry/type/Planet.java'
PROOF = '/root/C08SectorAllowLaunchSchematicsProof'
SCHEMATICS_OWNER = 'SourceContentRegistryRuntimeState.source_sector_allow_launch_schematics_state'
TESTS = ['test_c08_sector_allow_launch_schematics_registration', 'test_all_c08_sector_allow_launch_schematics_input_evidence_is_exact', 'test_sector_allow_launch_schematics_state', 'test_reference_graph_and_actual_c08_sector_allow_launch_schematics']
# The slice sources the N2604 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/type/Sector.java',
    'core/src/mindustry/type/SectorPreset.java',
    'core/src/mindustry/type/Planet.java',
]
FORMULA = '        return (preset != null && preset.overrideLaunchDefaults) ? preset.allowLaunchSchematics : planet.allowLaunchSchematics;'
EXACT_EXPRS = [
    '    public boolean allowLaunchSchematics(){',
    FORMULA,
    'public class Sector{',
]
JAVA_METHOD = 'Sector.allowLaunchSchematics()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Sector.allowLaunchSchematics() Windows Godot proof -- debt in GOAL.md section 5: the N2604 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Sector.allowLaunchSchematics() is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `Sector.allowLaunchSchematics()` is 0-hit (whitespace-normalized), the body literal `return (preset != null && preset.overrideLaunchDefaults) ? preset.allowLaunchSchematics : planet.allowLaunchSchematics;` is 0-hit in ledger exact_exprs, and the registry has 0 `source_sector_allow_launch_schematics` symbols before this slice. No GD function computes the Sector allowLaunchSchematics branch yet.',
    'The other two Sector methods of the N2604 bundle (Sector.allowLaunchLoadout(), Sector.hasSave()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Sector allowLaunchSchematics.',
    'The Java ternary is lazy and the GD port uses the lazy GD ternary (`x if cond else y`, never the C-style form): the frame carries all four bools precomputed (preset presence, the preset override flag, the preset value, the planet value), so neither side reads a live Sector/SectorPreset/Planet object. The proof pins the preset branch winning in both directions and the planet branch serving no-preset and no-override frames; the result is a real bool (TYPE_BOOL, not int 1).',
    'Sector.unlocked()/locked() are NOT ported here (they call the live hasBase()) and Sector.getSize() is already ported (N2593, a PlanetGenerator call-site) -- different methods, no claim on them from this slice.',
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

    schematics_inputs = {
        'preset_present': a('bool', '    public @Nullable SectorPreset preset;', 'Whether the sector has a preset (Sector.java:33, `public @Nullable SectorPreset preset;`): the `preset != null` half of the Java condition, precomputed as a bool.', source=SECTOR),
        'preset_override_launch_defaults': a('bool', '    public boolean overrideLaunchDefaults = false;', 'Whether the preset overrides launch defaults (SectorPreset.java:33, `public boolean overrideLaunchDefaults = false;`): the second half of the Java condition, precomputed as a bool.', source=SECTOR_PRESET),
        'preset_allow_launch_schematics': a('bool', '    public boolean allowLaunchSchematics = false;', 'The preset launch-schematics flag (SectorPreset.java:35, `public boolean allowLaunchSchematics = false;`): the value returned when a present preset overrides launch defaults, precomputed as a bool.', source=SECTOR_PRESET),
        'planet_allow_launch_schematics': a('bool', '    public boolean allowLaunchSchematics = false;', 'The planet launch-schematics flag (Planet.java:115, `public boolean allowLaunchSchematics = false;`): the value returned when there is no overriding preset, precomputed as a bool.', source=PLANET),
    }
    schematics_outputs = {
        'allow_launch_schematics': a('bool', FORMULA, 'Whether schematics may launch from this sector (Sector.java:93-95): the preset flag when a present preset overrides launch defaults, else the planet flag -- a real bool (TYPE_BOOL), not int 1.'),
    }
    return schematics_inputs, schematics_outputs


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
        print('%d/%d exprs present' % (total, total))
        return 1
    print('%d/%d exprs present' % (total, total))
    return 0


def main():
    symbols = {}
    schematics_inputs, schematics_outputs = definitions()

    entries = [
        ('N2604', SCHEMATICS_OWNER, 'source_sector_allow_launch_schematics_state', SECTOR, 'mindustry.type.Sector', JAVA_METHOD, schematics_inputs, schematics_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Sector.allowLaunchSchematics() state from Sector.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Sector.allowLaunchSchematics() state from Sector.java.'))
        all_names.extend(names)

    # The N2604 ledger entry is shared by the three bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2604', {})
    source_symbols.upsert_source_slice(GODOT, 'N2604', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), SECTOR),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Sector'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SCHEMATICS_OWNER),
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
