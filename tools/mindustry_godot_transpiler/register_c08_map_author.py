"""Register Map.author() (N2589, bundled).

Map.author() (Map.java:132-134) is the second of
the five bundled methods of N2589 (batch C8-22
BACKUP-D, the Map tag-chain: name/author/
description delegate into tag(String), tag
delegates into hasTag(String)):
    public String author(){
        return tag("author");
    }
on `public class Map implements
Comparable<Map>, Publishable` (Map.java:20).
A pure delegate into tag("author") (Map.java:
152-154), which falls back to the precomputed
bundle value "Unknown" (bundle.properties:456)
when the "author" tag is missing, empty or
whitespace-only. Two input symbols (tags, the
StringMap field `public final StringMap tags;`
(Map.java:24), and unknown_text, the precomputed
fallback) + one result symbol (author).

NOT a twin-register: the distinctive body
literal `return tag("author");` is 0-hit in
ledger exact_exprs (main-thread verified).
The generic signature line `public String
author(){` is not quoted by any other slice.
One slice source for the method itself:
Map.java.

Bundled-slice note: this script registers ONLY
the Map author. The other four methods (name,
description, tag(String), hasTag(String)) have
their own register scripts and merge into the
SAME N2589 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ",
the N1800/N1999 precedent); the merge is
idempotent and order preserving, so the scripts
run in Java order and any single run leaves the
entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
MAP = 'core/src/mindustry/maps/Map.java'
PROOF = '/root/C08MapAuthorProof'
AUTHOR_OWNER = 'SourceMapState.source_map_author_state'
TESTS = ['test_c08_map_author_registration', 'test_all_c08_map_author_input_evidence_is_exact', 'test_map_author_state', 'test_reference_graph_and_actual_c08_map_author']
# The 1 slice source the N2589 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear
# verbatim in this file.
SLICE_SOURCES = [
    'core/src/mindustry/maps/Map.java',
]
TAGS_FIELD = '    public final StringMap tags;'
TAG_RETURN = '        return hasTag(name) ? tags.get(name) : Core.bundle.get("unknown", "unknown");'
EXACT_EXPRS = [
    '    public String author(){',
    '        return tag("author");',
    'public class Map implements Comparable<Map>, Publishable{',
]
JAVA_METHOD = 'Map.author()'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'Map.author() Windows Godot proof -- debt in GOAL.md section 5: the N2589 proof runs headless on Linux here and waits for a Windows Godot run.',
    'Map.author() is CLEAN, verified by the main thread (2026-12-05), no twin-register needed: java_method `Map.author()` is 0-hit, the body literal `return tag("author");` is 0-hit in ledger exact_exprs, and the registry has 0 `map_author` symbols before this slice. No GD function computes the Map author yet.',
    'The other Map methods of the N2589 bundle (name(), description(), tag(String), hasTag(String)) are separate GD functions in the same slice, with their own register scripts -- this script ports ONLY the Map author.',
    'Do NOT confuse author() with plainAuthor() (Map.java:144-146, Strings.stripColors -- NOT pure).',
    'The frame carries the tags Dictionary and the precomputed unknown_text ("Unknown", bundle.properties:456) -- never the live Map. author() delegates into tag("author") (Map.java:152-154), which delegates into hasTag(String) (Map.java:156-158); both callees stand AFTER author() in the GD file, mirroring Java order.',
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
    def a(typ, expr, rule, source=MAP, **extra):
        return backed(typ, source, expr, rule, **extra)

    author_inputs = {
        'tags': a('Dictionary', TAGS_FIELD, 'The map tags (Map.java:24, `public final StringMap tags;`): a StringMap of String values -- the GD frame carries it as a Dictionary with real String values (Dictionary Godot type-strict).'),
        'unknown_text': a('String', TAG_RETURN, 'The precomputed fallback text (Map.java:153, `Core.bundle.get("unknown", "unknown")`): the bundle VALUE "Unknown" (bundle.properties:456) -- NEVER the lowercase bundle KEY "unknown" (that is the key passed to Core.bundle.get, not the value it returns).'),
    }
    author_outputs = {
        'author': a('String', '        return tag("author");', 'The map author (Map.java:132-134, `return tag("author");`): the "author" tag value, or the precomputed "Unknown" when the tag is missing, empty or whitespace-only.'),
    }
    return author_inputs, author_outputs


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
    author_inputs, author_outputs = definitions()

    entries = [
        ('N2589', AUTHOR_OWNER, 'source_map_author_state', MAP, 'mindustry.maps.Map', JAVA_METHOD, author_inputs, author_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed Map.author() state from Map.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed Map.author() state from Map.java.'))
        all_names.extend(names)

    # The N2589 ledger entry is shared by the five bundled
    # methods: merge this method's data into whatever the
    # sibling scripts already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2589', {})
    source_symbols.upsert_source_slice(GODOT, 'N2589', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), MAP),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.maps.Map'),
        java_method=_merge_combined(existing.get('java_method', ''), JAVA_METHOD),
        godot_owner=_merge_combined(existing.get('godot_owner', ''), AUTHOR_OWNER),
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
