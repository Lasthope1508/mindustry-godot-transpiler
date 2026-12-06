"""Register Category.prev() (N2599, bundled).

Category.prev() (Category.java:27-29) is the
first of the four bundled methods of N2599
(batch C8-24 BACKUP-D, the Category +
showUnlock pairs): a pure enum step-back,
    public Category prev(){
        return all[(ordinal() - 1 + all.length) % all.length];
    }
on `public enum Category` (Category.java:3).
Category has exactly 10 values in declaration
order (Category.java:4-22): turret,
production, distribution, liquid, power,
defense, crafting, units, effect, logic; `all
= values()` (Category.java:24). The frame
passes only the precomputed int ordinal of the
receiver, never a live Category enum. One
input symbol (ordinal) + one result symbol
(prev, the NAME of the previous value -- a
String, NOT the ordinal int, the ContentType
string precedent).

NOT a twin-register: the distinctive body
literal `return all[(ordinal() - 1 +
all.length) % all.length];` is 0-hit in ledger
exact_exprs (main-thread verified), and the
decl `public Category prev(){` is 0-hit. One
slice source: Category.java.

Bundled-slice note: this script registers ONLY
the Category.prev() method. The other three
methods (Category.next, StatusEffect.showUnlock,
UnlockableContent.showUnlock) have their own
register scripts and merge into the SAME N2599
ledger entry (combined java_method / godot_owner
/ runtime_proof joined with "; ", the
N1800/N1999 precedent); the merge is idempotent
and order preserving, so the scripts run in
alphabetical class order then Java order in
class (Category prev 27 -> Category next 31 ->
StatusEffect showUnlock 140 ->
UnlockableContent showUnlock 234) and any
single run leaves the entry coherent.

Mirror note: this bundle is the ONLY C8-24
bundle whose java_source contains "/type/"
(Category.java + StatusEffect.java are under
type/) -- the merged contract goes into the
canonical source_api_contracts.json AND the
type mirror source_modules/type_api_contracts.json,
and the slice entry appears in
source_modules/type_slices.json (both shards
are rebuilt from the canonical files by the
register-script tail loop).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
CATEGORY = 'core/src/mindustry/type/Category.java'
PROOF = '/root/C08CategoryPrevProof'
PREV_OWNER = 'SourceContentRegistryRuntimeState.source_category_prev_state'
TESTS = ['test_c08_category_prev_registration', 'test_all_c08_category_prev_input_evidence_is_exact', 'test_category_prev_state', 'test_reference_graph_and_actual_c08_category_prev']
# The slice source the N2599 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/type/Category.java',
]
RETURN_LINE = '        return all[(ordinal() - 1 + all.length) % all.length];'
EXACT_EXPRS = [
    '    public Category prev(){',
    RETURN_LINE,
    '    }',
]
JAVA_METHOD = 'Category.prev()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Category.prev() Windows Godot proof -- debt in GOAL.md section 5: the N2599 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Category.prev() is CLEAN, verified by the main thread (2026-12-06), no twin-register needed: java_method `Category.prev()` is 0-hit, the body literal `return all[(ordinal() - 1 + all.length) % all.length];` is 0-hit in ledger exact_exprs, and the registry has 0 `category_prev` symbols before this slice. The decl `public Category prev(){` is 0-hit. No GD function computes the Category step-back yet.',
    'The other three N2599 methods (Category.next, StatusEffect.showUnlock, UnlockableContent.showUnlock) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY Category.prev().',
    'Category has exactly 10 values in declaration order (Category.java:4-22): turret, production, distribution, liquid, power, defense, crafting, units, effect, logic; `all = values()` (Category.java:24). The GD function keeps the 10 names in exact enum order and indexes with (ordinal - 1 + 10) % 10; the proof pins the wrap (ordinal 0 -> logic, ordinal 9 -> effect). The result is the enum NAME (a String), NOT the ordinal int.',
    'Category.prev() takes the precomputed int ordinal of the receiver as its only input -- the frame never passes a live Category enum. The ordinal input is backed by the return line itself (the only Category.java line mentioning ordinal()).',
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
    def a(typ, expr, rule, source=CATEGORY, **extra):
        return backed(typ, source, expr, rule, **extra)

    prev_inputs = {
        'ordinal': a('int', RETURN_LINE, 'The receiver ordinal (Category.java:28, `ordinal()` in `return all[(ordinal() - 1 + all.length) % all.length];`): a precomputed int in 0..9 following the Category declaration order (turret=0, production=1, distribution=2, liquid=3, power=4, defense=5, crafting=6, units=7, effect=8, logic=9) -- the frame model of the enum receiver, since Java never passes the enum object itself.'),
    }
    prev_outputs = {
        'prev': a('String', RETURN_LINE, 'The NAME of the previous Category value (Category.java:27-29, `return all[(ordinal() - 1 + all.length) % all.length];`): the enum name as a String (turret/production/distribution/liquid/power/defense/crafting/units/effect/logic), wrapping ordinal 0 -> logic -- the ContentType string precedent, never the ordinal int.'),
    }
    return prev_inputs, prev_outputs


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
    prev_inputs, prev_outputs = definitions()

    entries = [
        ('N2599', PREV_OWNER, 'source_category_prev_state', CATEGORY, 'mindustry.type.Category', JAVA_METHOD, prev_inputs, prev_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Category.prev() state from Category.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Category.prev() state from Category.java.'))
        all_names.extend(names)

    # The N2599 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2599', {})
    source_symbols.upsert_source_slice(GODOT, 'N2599', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), CATEGORY),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.type.Category'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), PREV_OWNER),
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
