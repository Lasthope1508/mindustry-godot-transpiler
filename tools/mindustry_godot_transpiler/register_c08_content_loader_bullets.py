"""Register ContentLoader.bullets() (N2596, bundled).

ContentLoader.bullets()
(ContentLoader.java:320-322) is the first of the
four bundled methods of N2596 (batch C8-24
SLOT-A, the getBy plural family -- the last four
plural getBy delegates): a pure delegate into
getBy (N2558) with the type ordinal fixed to 3
(bullet) --
`return getBy(ContentType.bullet);` -- no logic
copied, no bounds-check, the Seq itself is
returned (the reference, not a copy). The whole
class ContentLoader is 0-hit in the ledger for
this method, so this slice is CLEAN -- no
twin-register, no deferred reserves it.

Traps, all pinned by the proof (draft C8-24 §1):
(a) the delegate fixes the ordinal to 3 -- the
function takes no ordinal, it always returns the
bullet Seq (the proof pins that the result equals
getBy(3, map) and differs from getBy(0, map));
(b) element order is id order -- the first
element is the id-0 bullet (the proof pins
contents[0] and the full order against a
synthetic frame, whose bullet entry is
["placeholder", "spaceLiquid",
"damageLightning"] in id order -- the real
field names of Bullets.java:11-14); (c) the
returned Seq is the reference, not a copy -- the
frame returns the input Array as-is (the proof
pins the alias: mutating the returned Array
mutates the frame entry); (d) bullets() returns
a Seq<BulletType>, not a single BulletType --
unlike bullet(int) (ContentLoader.java:324-326)
which returns one BulletType by id; (e)
bullets() declares Seq<BulletType> but getBy
returns Seq<Content> (unchecked generic in
Java) -- the GD delegate follows blocks() and
does NOT cast.

One GD function on the existing file
SourceContentRegistryRuntimeState.gd (home of the
content-registry state functions, the N2493
precedent), placed after
source_content_loader_liquid_int_state (N2562)
and before
source_content_loader_status_effects_state
(N2569) by Java order (312 < 320 < 328). NOTE
(the N2580 lesson): draft C8-24 §1 says bullets
sits between item_string and liquid_int -- that
is WRONG by Java order (320 > 312); the file
follows the actual Java lines, not the draft's
placement. One slice source: ContentLoader.java.
This slice is the sixth plural-getBy delegate
(after blocks() N2566, statusEffects() N2569,
sectors() N2572, units() N2575 and planets()
N2576); the other three N2596 methods
(weathers, unitStances, unitCommands) have
their own register scripts and merge into the
SAME N2596 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ",
the N1800/N1999 precedent).
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
CONTENT_LOADER = 'core/src/mindustry/core/ContentLoader.java'
PROOF = '/root/C08ContentLoaderBulletsProof'
BULLETS_OWNER = 'SourceContentRegistryRuntimeState.source_content_loader_bullets_state'
TESTS = ['test_c08_content_loader_bullets_registration', 'test_all_c08_content_loader_bullets_input_evidence_is_exact', 'test_content_loader_bullets_state', 'test_reference_graph_and_actual_c08_content_loader_bullets']
# The slice source the N2596 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/core/ContentLoader.java',
]
EXACT_EXPRS = [
    '    public Seq<BulletType> bullets(){',
    '        return getBy(ContentType.bullet);',
    '    }',
]
JAVA_METHOD = 'ContentLoader.bullets()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'No bounds-check on the ordinal (ContentLoader.java:321): `return getBy(ContentType.bullet);` -- getBy returns contentMap[type.ordinal()] with no guard (an ordinal outside the array is a Java ArrayIndexOutOfBounds, NOT null); the delegate fixes the ordinal to 3 (bullet), so only the bullet Seq is ever read, pinned by the proof (the result equals getBy(3, map) and differs from getBy(0, map)).',
    'Passthrough of the Seq reference (ContentLoader.java:321): `return getBy(ContentType.bullet);` -- Java returns the Seq itself, not a copy; the frame returns the input Array as-is, pinned by the proof (appending to the returned Array grows the frame entry too -- the alias, not a duplicate).',
    'Element order is id order (ContentLoader.java:321, Bullets.java:11-14): the bullet Seq is indexed by content id, so the first element is the id-0 bullet; the proof pins contents[0] and the full element order against a synthetic frame (the bullet entry ["placeholder", "spaceLiquid", "damageLightning"] -- the real field names of Bullets.java).',
    'bullets() returns a Seq<BulletType>, not a single BulletType (ContentLoader.java:320-322): `public Seq<BulletType> bullets(){ return getBy(ContentType.bullet); }` -- unlike bullet(int) (ContentLoader.java:324-326), which returns one BulletType by id; the proof pins the result is an Array with more than one element.',
    'ContentLoader.bullets() Windows Godot proof -- debt in GOAL.md section 5: the N2596 proof runs headless on Linux here and waits for a Windows Godot run.',
]

DELEGATE_COND = '        return getBy(ContentType.bullet);'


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
    def a(typ, expr, rule, source=CONTENT_LOADER, **extra):
        return backed(typ, source, expr, rule, **extra)

    bullets_inputs = {
        'content_map': a('Array', DELEGATE_COND, 'The full contentMap (ContentLoader.java:29, `private Seq<Content>[] contentMap`, indexed by ContentType.ordinal()); each entry is an Array of content identifiers (strings) for that type, in id order -- the frame model of the per-type Seq. The delegate reads only the bullet entry (ordinal 3).'),
    }
    bullets_outputs = {
        'contents': a('Array', DELEGATE_COND, 'The Seq of bullets (ContentLoader.java:320-322, the whole method: the Array of bullet identifiers, in id order -- the Seq itself, returned by reference, not a copy).'),
    }
    return bullets_inputs, bullets_outputs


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
    bullets_inputs, bullets_outputs = definitions()

    entries = [
        ('N2596', BULLETS_OWNER, 'source_content_loader_bullets_state', CONTENT_LOADER, 'mindustry.core.ContentLoader', JAVA_METHOD, bullets_inputs, bullets_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed ContentLoader.bullets() state from ContentLoader.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed ContentLoader.bullets() state from ContentLoader.java.'))
        all_names.extend(names)

    # The N2596 ledger entry is shared by the four bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2596', {})
    source_symbols.upsert_source_slice(GODOT, 'N2596', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), CONTENT_LOADER),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.ContentLoader'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), BULLETS_OWNER),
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
