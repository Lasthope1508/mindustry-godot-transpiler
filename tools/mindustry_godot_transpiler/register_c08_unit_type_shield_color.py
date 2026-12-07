"""Register UnitType.shieldColor(Unit) (N2608, bundled).

UnitType.shieldColor(Unit) (UnitType.java:1597-1599)
is one of the eight bundled methods of N2608 (batch
C8-26 SLOT-A3, Tier A, plan doc §7.3 -- the whole
Planet/Sector/UnitType leftovers bundle bundles into
1 slice number: same GD home, same frame; N2608 ports
getStartSector + getLightNormal + getLight + getSize
+ toString + project + needsBodyOutline +
shieldColor):
    public Color shieldColor(Unit unit){
        return shieldColor == null ? unit.team.color : shieldColor;
    }
on `public class UnitType extends UnlockableContent
implements Senseable` (UnitType.java:43). A pure
branch on precomputed Colors: the shieldColor field
when set, else the unit team color. Three input
symbols (shield_color_present + shield_color +
team_color) + one result symbol (shield_color).
Colors are Variant in the schema (no "Color" type
exists -- the N2587 barColor precedent).

NOT a twin-register: the distinctive body
literal `return shieldColor == null ? unit.team.color : shieldColor;`
paired with the decl `public Color shieldColor(Unit unit){`
is 0-hit in ledger exact_exprs (main-thread verified).
One slice source for the method itself: UnitType.java.

Bundled-slice note: this script registers ONLY
the UnitType shieldColor. The other seven methods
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
UNIT_TYPE = 'core/src/mindustry/type/UnitType.java'
PROOF = '/root/C08UnitTypeShieldColorProof'
SHIELD_COLOR_OWNER = 'SourceContentRegistryRuntimeState.source_unit_type_shield_color_state'
TESTS = ['test_c08_unit_type_shield_color_registration', 'test_all_c08_unit_type_shield_color_input_evidence_is_exact', 'test_unit_type_shield_color_state', 'test_reference_graph_and_actual_c08_unit_type_shield_color']
# The 1 slice source the N2608 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/UnitType.java',
]
FORMULA = '        return shieldColor == null ? unit.team.color : shieldColor;'
EXACT_EXPRS = [
    '    public Color shieldColor(Unit unit){',
    FORMULA,
    'public class UnitType extends UnlockableContent implements Senseable{',
]
JAVA_METHOD = 'UnitType.shieldColor(Unit)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'UnitType.shieldColor(Unit) Windows Godot proof -- debt in GOAL.md section 5: the N2608 proof runs headless on Linux here and waits for a Windows Godot run.',
    'UnitType.shieldColor(Unit) is CLEAN, verified by the main thread (2026-12-07), no twin-register needed: java_method `UnitType.shieldColor(Unit)` is 0-hit (whitespace-normalized), the decl+return pair (`public Color shieldColor(Unit unit){` + `return shieldColor == null ? unit.team.color : shieldColor;`) is 0-hit in ledger exact_exprs, and the registry has 0 `source_unit_type_shield_color` symbols before this slice. No GD function computes the UnitType shield color yet.',
    'The other seven Planet/Sector/UnitType methods of the N2608 bundle (Planet.getStartSector(), Planet.getLightNormal(), Sector.getLight(), Sector.getSize(), Sector.toString(), SectorRect.project(float, float), UnitType.needsBodyOutline()) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the UnitType shieldColor.',
    'The frame carries the presence of the @Nullable shieldColor field (UnitType.java:297, `public @Nullable Color shieldColor;`) as a precomputed bool plus the shield color and the unit team color as precomputed Colors -- the live UnitType and Unit are never carried into the frame. Colors are Variant in the schema (no "Color" type exists -- the N2587 barColor precedent). The GD ternary is lazy, so the absent branch never reads the shield color, mirroring how Java only reads the chosen side. The proof pins the absent branch with a dummy shield color that differs from the team color.',
    'UnitType lightColor (UnitType.java:295) and the shield rendering that consumes shieldColor are NOT ported here and this slice holds no claim on them.',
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
    def a(typ, expr, rule, source=UNIT_TYPE, **extra):
        return backed(typ, source, expr, rule, **extra)

    shield_color_inputs = {
        'shield_color_present': a('bool', '    public @Nullable Color shieldColor;', 'Whether the shield color field is set (UnitType.java:297, `public @Nullable Color shieldColor;`): the presence of the @Nullable shieldColor field, precomputed as a bool -- an absent shieldColor is a missing Color, not Color black.'),
        'shield_color': a('Variant', '    public @Nullable Color shieldColor;', 'The shield color value (UnitType.java:297, `public @Nullable Color shieldColor;`): the color used for the unit shield when the field is set -- the precomputed Color the present branch returns. Colors are Variant in the schema (no "Color" type exists -- the N2587 barColor precedent).'),
        'team_color': a('Variant', 'unit.team.color', 'The unit team color (UnitType.java:1597-1599, `unit.team.color` in the return line): the color of the unit\'s team, precomputed as a Color -- the precomputed Color the absent branch returns. Colors are Variant in the schema (no "Color" type exists -- the N2587 barColor precedent).'),
    }
    shield_color_outputs = {
        'shield_color': a('Variant', FORMULA, 'The shield color of this unit type (UnitType.java:1597-1599, `return shieldColor == null ? unit.team.color : shieldColor;`): the shield color when set, else the unit team color -- a Color value (Variant in the schema, no "Color" type exists -- the N2587 barColor precedent).'),
    }
    return shield_color_inputs, shield_color_outputs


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
    shield_color_inputs, shield_color_outputs = definitions()

    entries = [
        ('N2608', SHIELD_COLOR_OWNER, 'source_unit_type_shield_color_state', UNIT_TYPE, 'mindustry.type.UnitType', JAVA_METHOD, shield_color_inputs, shield_color_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UnitType.shieldColor(Unit) state from UnitType.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UnitType.shieldColor(Unit) state from UnitType.java.'))
        all_names.extend(names)

    # The N2608 ledger entry is shared by the eight bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2608', {})
    source_symbols.upsert_source_slice(GODOT, 'N2608', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), UNIT_TYPE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.UnitType'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SHIELD_COLOR_OWNER),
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
