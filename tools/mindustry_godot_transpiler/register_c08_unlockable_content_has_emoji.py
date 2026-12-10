"""Register UnlockableContent.hasEmoji() (N2668, bundled).

UnlockableContent.hasEmoji() (UnlockableContent.java:214/215) is one of the thirteen bundled
methods of N2668 (batch C8-38, C8-31 SLOT-A2, Tier A, MIRROR):
        public boolean hasEmoji(){
        return Fonts.hasUnicodeStr(name);
on `public abstract class UnlockableContent extends MappableContent{` (UnlockableContent.java). Frame (draft C8-31 section 2):
the lookup key is the precomputed content `name` and the Fonts
maps are precomputed (Fonts.java:39-49 -- unicodeIcons is an
ObjectIntMap<String> name -> Iconc codepoint, stringIcons is an
ObjectMap<String, String> name -> one-char String, both populated
at load by unicodeIcons.put(name, ch) / stringIcons.put(name,
((char)ch) + "") at Fonts.java:140-141); the live Fonts class is
never carried into the frame. GD reads the map with the Java
default ("" for emoji, 0 for emojiChar, false for hasEmoji).

NOT a twin-register: the body line `return Fonts.hasUnicodeStr(name);` is 0-hit in ledger
exact_exprs (main-thread verified at HEAD b441a404), and the class
line is decl-share, not a body twin. One slice source for the method
itself: core/src/mindustry/ctype/UnlockableContent.java.

Bundled-slice note: this script registers ONLY UnlockableContent.hasEmoji(). The other
twelve methods of N2668 have their own register scripts and merge
into the SAME N2668 ledger entry (combined java_method / godot_owner /
runtime_proof joined with "; ", the N1800/N1999 precedent); the merge
is idempotent and order preserving. MIRROR: see the icon scripts --
the merged contract is created by /tmp/merge_n2668.py AFTER all 13
register scripts run.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/ctype/UnlockableContent.java'
PROOF = '/root/C08UnlockableContentHasEmojiProof'
OWNER = 'SourceContentRegistryRuntimeState.source_unlockable_content_has_emoji_state'
TESTS = [
    "test_c08_unlockable_content_has_emoji_registration",
    "test_all_c08_unlockable_content_has_emoji_input_evidence_is_exact",
    "test_unlockable_content_has_emoji_state",
    "test_reference_graph_and_actual_c08_unlockable_content_has_emoji"
]
# The slice sources the N2668 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/ctype/UnlockableContent.java',
]
FORMULA = '        return Fonts.hasUnicodeStr(name);'
EXACT_EXPRS = [
    "    public boolean hasEmoji(){",
    "        return Fonts.hasUnicodeStr(name);",
    "public abstract class UnlockableContent extends MappableContent{"
]
JAVA_METHOD = 'UnlockableContent.hasEmoji()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries).
DEFERRED = [
    "UnlockableContent.hasEmoji() Windows Godot proof -- debt in GOAL.md section 5: the N2668 proof runs headless on Linux here and waits for a Windows Godot run.",
    "UnlockableContent.hasEmoji() is CLEAN, verified by the main thread (2026-12-10, HEAD b441a404): java_method `UnlockableContent.hasEmoji()` is 0-hit, the decl+return pair is the twin test and this method return line `return Fonts.hasUnicodeStr(name);` is 0-hit in ledger exact_exprs, the registry has 0 sibling symbols before this slice. No twin-register needed.",
    "Frame (C8-31 SLOT-A2): the lookup key is the precomputed content name and the Fonts maps are precomputed (Fonts.java:140-141, unicodeIcons.put(name, ch) / stringIcons.put(name, ((char)ch) + \"\")); GD reads the map with the Java default (\"\" for emoji, 0 for emojiChar, false for hasEmoji). The live Fonts class is never carried into the frame.",
    "UnlockableContent.hasEmoji() delegates to the static Fonts lookup (return Fonts.hasUnicodeStr(name);) -- GD does the dictionary read itself; there is no Fonts state to port in this slice.",
    "The other twelve methods of the N2668 bundle are separate GD functions in the same slice, each with its own register script -- this script ports ONLY UnlockableContent.hasEmoji()."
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
    def a(typ, expr, rule, source=JAVA_FILE, **extra):
        return backed(typ, source, expr, rule, **extra)

    method_inputs = {
        'name': a('String', FORMULA, 'The content name (UnlockableContent.java:214/215, `return Fonts.hasUnicodeStr(name);`): the lookup key into the precomputed Fonts maps (Fonts.java:39-49, unicodeIcons/stringIcons keyed by content name).'),
        'string_icons': a('Dictionary', FORMULA, 'The precomputed Fonts stringIcons map (Fonts.java:141, stringIcons.put(name, ((char)ch) + "")): content name -> one-char String. The live Fonts class is never carried into the frame.'),
    }
    method_outputs = {
        'has_emoji': a('bool', FORMULA, 'The emoji output (UnlockableContent.java:214/215, `return Fonts.hasUnicodeStr(name);`).'),
    }
    return method_inputs, method_outputs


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
    method_inputs, method_outputs = definitions()

    entries = [
        ('N2668', OWNER, 'source_unlockable_content_has_emoji', JAVA_FILE, 'mindustry.ctype.UnlockableContent', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
    ]
    all_names = []
    for sid, owner, prefix, source, cls, method, inputs, outputs, has_contract, return_type in entries:
        names = []
        for suffix, keys in [('input', inputs), ('result', outputs)]:
            if not keys:
                continue
            name = prefix + '_' + suffix
            for field, meta in keys.items():
                meta['used_by'] = [owner]
                # N2096 symbol naming: schema name + '.' + field.
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed UnlockableContent.hasEmoji() state from UnlockableContent.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed UnlockableContent.hasEmoji() state from UnlockableContent.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2668', {})
    source_symbols.upsert_source_slice(GODOT, 'N2668', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.ctype.UnlockableContent'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), OWNER),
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
