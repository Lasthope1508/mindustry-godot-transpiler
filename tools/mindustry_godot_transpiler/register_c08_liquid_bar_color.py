"""Register Liquid.barColor() (N2587, bundled).

Liquid.barColor() (Liquid.java:119-121) is one of
the two bundled methods of N2587 (batch C8-22
SLOT-B, plan doc §7.3 -- the whole Liquid pair
bundles into 1 slice number: same GD home, same
frame; N2587 ports canExtinguish + barColor):
    public Color barColor(){
        return barColor == null ? color : barColor;
    }
on `public class Liquid extends UnlockableContent
implements Senseable` (Liquid.java:20). A pure
branch on the presence of the @Nullable barColor
field (field `barColor`, Liquid.java:34): the bar
color when set, else the base color (field
`color`, Liquid.java:30). Three input symbols
(bar_color_present, bar_color, color) + one
result symbol (bar_color). Colors are Variant in
the schema (no "Color" type exists -- the
draw_state precedent).

NOT a twin-register: the distinctive body
literal `return barColor == null ? color :
barColor;` is 0-hit in ledger exact_exprs
(main-thread verified). The generic signature
line `public Color barColor(){` is not quoted by
any other slice. One slice source for the method
itself: Liquid.java.

Bundled-slice note: this script registers ONLY
the Liquid barColor. The other method
(canExtinguish) has its own register script and
merges into the SAME N2587 ledger entry
(combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order
preserving, so the scripts run in Java order and
any single run leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
LIQUID = 'core/src/mindustry/type/Liquid.java'
PROOF = '/root/C08LiquidBarColorProof'
BAR_COLOR_OWNER = 'SourceContentRegistryRuntimeState.source_liquid_bar_color_state'
TESTS = ['test_c08_liquid_bar_color_registration', 'test_all_c08_liquid_bar_color_input_evidence_is_exact', 'test_liquid_bar_color_state', 'test_reference_graph_and_actual_c08_liquid_bar_color']
# The 1 slice source the N2587 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/Liquid.java',
]
FORMULA = '        return barColor == null ? color : barColor;'
EXACT_EXPRS = [
    '    public Color barColor(){',
    FORMULA,
    'public class Liquid extends UnlockableContent implements Senseable{',
]
JAVA_METHOD = 'Liquid.barColor()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Liquid.barColor() Windows Godot proof -- debt in GOAL.md section 5: the N2587 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Liquid.barColor() is CLEAN, verified by the main thread (2026-12-05), no twin-register needed: java_method `Liquid.barColor()` is 0-hit, the body literal `return barColor == null ? color : barColor;` is 0-hit in ledger exact_exprs, and the registry has 0 `liquid_bar_color` symbols before this slice. No GD function computes the Liquid bar color yet.',
    'The other Liquid method of the N2587 bundle (Liquid.canExtinguish()) is a separate GD function in the same slice, with its own register script -- this script ports ONLY the Liquid barColor.',
    'N2581 deferred_exprs call Liquid.barColor() (with canExtinguish()) a "clean spare (draft §7) for later slices" -- that is a spare note, NOT a reservation: N2581 ports only getContentType() and holds no claim on this method. Liquid.isHidden() (N2583, same file) is already ported and is a different method (a field read, not the bar-color branch).',
    'The frame carries the PRESENCE of the @Nullable barColor field (Liquid.java:34) as a bool plus both Colors precomputed (color Liquid.java:30) -- never the live Liquid. An absent barColor is a missing Color, signalled by bar_color_present, NOT Color black -- a black bar color still wins when present. The Java field `barColor` and the method `barColor()` share a name; the GD side has only the function source_liquid_bar_color_state and the result key "bar_color". Colors are Variant in the schema (no "Color" type exists -- the draw_state precedent).',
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
    def a(typ, expr, rule, source=LIQUID, **extra):
        return backed(typ, source, expr, rule, **extra)

    bar_color_inputs = {
        'bar_color_present': a('bool', '    public @Nullable Color barColor;', 'Whether the bar color field is set (Liquid.java:34, `public @Nullable Color barColor;`): the presence of the @Nullable barColor field, precomputed as a bool -- an absent barColor is a missing Color, not Color black.'),
        'bar_color': a('Variant', '    public @Nullable Color barColor;', 'The bar color value (Liquid.java:34, `public @Nullable Color barColor;`): the color used in bars when the field is set -- the precomputed Color the present branch returns. Colors are Variant in the schema (no "Color" type exists -- the draw_state precedent).'),
        'color': a('Variant', '    public Color color;', 'The base liquid color (Liquid.java:30, `public Color color;`): the color used in pipes and on the ground -- the precomputed Color the absent branch returns. Colors are Variant in the schema (no "Color" type exists -- the draw_state precedent).'),
    }
    bar_color_outputs = {
        'bar_color': a('Variant', FORMULA, 'The bar color of this liquid (Liquid.java:119-121, `return barColor == null ? color : barColor;`): the bar color when set, else the base color -- a Color value (Variant in the schema, no "Color" type exists -- the draw_state precedent).'),
    }
    return bar_color_inputs, bar_color_outputs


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
    bar_color_inputs, bar_color_outputs = definitions()

    entries = [
        ('N2587', BAR_COLOR_OWNER, 'source_liquid_bar_color_state', LIQUID, 'mindustry.type.Liquid', JAVA_METHOD, bar_color_inputs, bar_color_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Liquid.barColor() state from Liquid.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Liquid.barColor() state from Liquid.java.'))
        all_names.extend(names)

    # The N2587 ledger entry is shared by the two bundled
    # methods: merge this method's data into whatever the
    # sibling script already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2587', {})
    source_symbols.upsert_source_slice(GODOT, 'N2587', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), LIQUID),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Liquid'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), BAR_COLOR_OWNER),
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
