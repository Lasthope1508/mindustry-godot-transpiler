"""Register UnlockableContent.showUnlock() (N2599, bundled).

UnlockableContent.showUnlock()
(UnlockableContent.java:234-236) is the fourth
of the four bundled methods of N2599 (batch
C8-24 BACKUP-D, the Category + showUnlock
pairs): a zero-param constant base default,
    public boolean showUnlock(){
        return true;
    }
on `public abstract class UnlockableContent
extends MappableContent`
(UnlockableContent.java:25). It returns true,
so an unlock notification toast is shown for
unlockable content unless an override says
otherwise (StatusEffect.showUnlock, N2599 D3,
returns false). Zero params: no input schema
(the N2486/N2422 precedent) -- one result
symbol (show_unlock).

NOT a twin-register: the distinctive body
literal `return true;` is generic (59 hits in
ledger exact_exprs) but the decl+return PAIR
is empty (main-thread verified), and the decl
`public boolean showUnlock(){` is shared with
the StatusEffect override (D3, `return
false;`) -- a different class returning a
different value, a name collision only, not a
twin (the N2493 precedent). One slice source:
UnlockableContent.java (ctype/, NOT type/ --
the merged contract's java_source still
contains "/type/" through Category.java and
StatusEffect.java, so the bundle mirrors).

Bundled-slice note: this script registers ONLY
the UnlockableContent.showUnlock() method. The
other three methods (Category.prev,
Category.next, StatusEffect.showUnlock) have
their own register scripts and merge into the
SAME N2599 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ",
the N1800/N1999 precedent); the merge is
idempotent and order preserving, so the scripts
run in alphabetical class order then Java order
in class (Category prev 27 -> Category next 31
-> StatusEffect showUnlock 140 ->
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
UNLOCKABLE_CONTENT = 'core/src/mindustry/ctype/UnlockableContent.java'
PROOF = '/root/C08UnlockableContentShowUnlockProof'
SHOW_UNLOCK_OWNER = 'SourceContentRegistryRuntimeState.source_unlockable_content_show_unlock_state'
TESTS = ['test_c08_unlockable_content_show_unlock_registration', 'test_all_c08_unlockable_content_show_unlock_input_evidence_is_exact', 'test_unlockable_content_show_unlock_state', 'test_reference_graph_and_actual_c08_unlockable_content_show_unlock']
# The slice source the N2599 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in this file.
SLICE_SOURCES = [
    'core/src/mindustry/ctype/UnlockableContent.java',
]
EXACT_EXPRS = [
    '    public boolean showUnlock(){',
    '        return true;',
    'public abstract class UnlockableContent extends MappableContent{',
]
JAVA_METHOD = 'UnlockableContent.showUnlock()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'UnlockableContent.showUnlock() Windows Godot proof -- debt in GOAL.md section 5: the N2599 proof runs headless on Linux here and waits for a Windows Godot run.',
    'UnlockableContent.showUnlock() is CLEAN, verified by the main thread (2026-12-06), no twin-register needed: java_method `UnlockableContent.showUnlock()` is 0-hit, and the decl+return pair is empty -- the decl `public boolean showUnlock(){` is shared with the StatusEffect override (N2599 D3, `return false;`), a different class returning a different value, a name collision only, not a twin (the N2493 precedent). The generic literal `return true;` alone is not a twin. No GD function computes the UnlockableContent showUnlock default yet.',
    'The other three N2599 methods (Category.prev, Category.next, StatusEffect.showUnlock) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY UnlockableContent.showUnlock().',
    'UnlockableContent.showUnlock() is a zero-param constant base default: it always returns true, so an unlock toast is shown unless an override says otherwise. Do NOT confuse it with UnlockableContent.isHidden() (a spare, C8-24 section 7 S3 -- a different method) or with logicVisible() (UnlockableContent.java:238-240, `return !isHidden();`).',
    'UnlockableContent.showUnlock() has no inputs (zero params): no input schema is registered (the N2486/N2422 precedent -- an empty keys object fails state-schema validation). The single result symbol is show_unlock, a real bool (TYPE_BOOL), not int 0/1.',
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
    def a(typ, expr, rule, source=UNLOCKABLE_CONTENT, **extra):
        return backed(typ, source, expr, rule, **extra)

    show_unlock_inputs = {}
    show_unlock_outputs = {
        'show_unlock': a('bool', '        return true;', 'Whether to show an unlock notification toast for this content (UnlockableContent.java:234-236, `return true;` -- the base default, documented at UnlockableContent.java:233 as whether to show a notification toast when this is unlocked): always true unless an override (StatusEffect.showUnlock, N2599 D3) says otherwise. A real bool (TYPE_BOOL), not int 1.'),
    }
    return show_unlock_inputs, show_unlock_outputs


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
    show_unlock_inputs, show_unlock_outputs = definitions()

    entries = [
        ('N2599', SHOW_UNLOCK_OWNER, 'source_unlockable_content_show_unlock_state', UNLOCKABLE_CONTENT, 'mindustry.ctype.UnlockableContent', JAVA_METHOD, show_unlock_inputs, show_unlock_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UnlockableContent.showUnlock() state from UnlockableContent.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UnlockableContent.showUnlock() state from UnlockableContent.java.'))
        all_names.extend(names)

    # The N2599 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2599', {})
    source_symbols.upsert_source_slice(GODOT, 'N2599', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), UNLOCKABLE_CONTENT),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.ctype.UnlockableContent'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), SHOW_UNLOCK_OWNER),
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
