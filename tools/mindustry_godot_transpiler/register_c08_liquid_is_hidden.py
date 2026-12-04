"""Register Liquid.isHidden() (N2583, bundled).

Liquid.isHidden() (Liquid.java:102-104) is one of
the seven bundled methods of N2583 (batch C8-21
SLOT-A, plan doc §7.3 -- the whole isHidden()
family bundles into 1 slice number: same decl,
same GD home, same frame; N2583 ports the 7
overrides of UnlockableContent.isHidden()):
    @Override
    public boolean isHidden(){
        return hidden;
    }
on `public class Liquid extends UnlockableContent
implements Senseable` (Liquid.java:20). One line,
returns the `hidden` field (Liquid.java:68,
`public boolean hidden;`), passed in as a
precomputed bool input. One input symbol
(hidden) + one result symbol (is_hidden).

NOT a twin-register: the distinctive body
literal `return hidden;` is 0-hit in ledger
exact_exprs (main-thread verified). The generic
signature line `public boolean isHidden(){` is
shared with N1359 Block.isHidden
(`return !buildVisibility.visible() &&
!state.rules.revealedBlocks.contains(this);`)
-- a different class returning a different
value, a name collision only, not a twin (the
decl+return pair is empty for this method).
One slice source: Liquid.java.

Bundled-slice note: this script registers ONLY
the Liquid override. The other six overrides
(Item, StatusEffect, UnitType, Weather,
SectorPreset, Planet) have their own register
scripts and merge into the SAME N2583 ledger
entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in
ContentType ordinal order and any single run
leaves the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
LIQUID = 'core/src/mindustry/type/Liquid.java'
PROOF = '/root/C08LiquidIsHiddenProof'
IS_HIDDEN_OWNER = 'SourceContentRegistryRuntimeState.source_liquid_is_hidden_state'
TESTS = ['test_c08_liquid_is_hidden_registration', 'test_all_c08_liquid_is_hidden_input_evidence_is_exact', 'test_liquid_is_hidden_state', 'test_reference_graph_and_actual_c08_liquid_is_hidden']
# The 1 slice source the N2583 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/Liquid.java',
]
FORMULA = '        return hidden;'
EXACT_EXPRS = [
    '    public boolean isHidden(){',
    FORMULA,
    'public class Liquid extends UnlockableContent implements Senseable{',
]
JAVA_METHOD = 'Liquid.isHidden()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Liquid.isHidden() Windows Godot proof -- debt in GOAL.md section 5: the N2583 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Liquid.isHidden() is CLEAN, verified by the main thread (2026-12-04), no twin-register needed: java_method `Liquid.isHidden()` is 0-hit, the body literal `return hidden;` is 0-hit in ledger exact_exprs, and the registry has 0 `liquid_is_hidden` symbols before this slice. The generic signature line `public boolean isHidden(){` is shared with N1359 Block.isHidden (`return !buildVisibility.visible() && !state.rules.revealedBlocks.contains(this);`) -- a different class returning a different value, a name collision only, not a twin. No GD function computes the Liquid override yet.',
    'The other six isHidden() overrides of the N2583 bundle (Item, StatusEffect, UnitType, Weather, SectorPreset, Planet) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY the Liquid override.',
    'Liquid.toString() (Liquid.java:184-186, `return localizedName;`), Liquid.canExtinguish() (Liquid.java:115-117) and Liquid.barColor() (Liquid.java:119-121) are NOT in this slice: toString is a clean spare for C8-21 SLOT-B; canExtinguish/barColor are clean spares for C8-21 BACKUP-E. Liquid.getAnimationFrame() (Liquid.java:106-108) uses Time.time and Liquid.willBoil() (Liquid.java:111-113) uses Attribute.heat.env() -- both non-pure, not slots.',
    'Liquid.isHidden() returns the hidden field (Liquid.java:68, `public boolean hidden;`) -- the GD function takes hidden as a precomputed bool input and returns it unchanged; no null-check, no clamp (Java does neither). The proof pins both values (true -> true, false -> false) as real bools (TYPE_BOOL, not int 0/1).',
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

    is_hidden_inputs = {
        'hidden': a('bool', '    public boolean hidden;', 'The Liquid hidden flag (Liquid.java:68, `public boolean hidden;`): a precomputed bool input, not hard-coded -- the frame model of whether this liquid is hidden in most UI.'),
    }
    is_hidden_outputs = {
        'is_hidden': a('bool', FORMULA, 'Whether the liquid is hidden (Liquid.java:102-104, `return hidden;`): the hidden field returned unchanged, a real bool (TYPE_BOOL), not int 0/1.'),
    }
    return is_hidden_inputs, is_hidden_outputs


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
    is_hidden_inputs, is_hidden_outputs = definitions()

    entries = [
        ('N2583', IS_HIDDEN_OWNER, 'source_liquid_is_hidden_state', LIQUID, 'mindustry.type.Liquid', JAVA_METHOD, is_hidden_inputs, is_hidden_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Liquid.isHidden() state from Liquid.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Liquid.isHidden() state from Liquid.java.'))
        all_names.extend(names)

    # The N2583 ledger entry is shared by the seven bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2583', {})
    source_symbols.upsert_source_slice(GODOT, 'N2583', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), LIQUID),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Liquid'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), IS_HIDDEN_OWNER),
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
