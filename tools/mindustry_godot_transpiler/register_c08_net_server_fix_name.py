"""Register NetServer.fixName(String) (N2669, bundled).

NetServer.fixName(String) (NetServer.java:1145-1166) is one of the
two bundled methods of N2669 (batch C8-38,
C8-31 SLOT-B1, Tier B, canonical-only):
    public String fixName(String name){
        name = name.trim().replace("\n", "").replace("\t", "");
        if(name.equals("[") || name.equals("]")){
            return "";
        }

        for(int i = 0; i < name.length(); i++){
            if(name.charAt(i) == '[' && i != name.length() - 1 && name.charAt(i + 1) != '[' && (i == 0 || name.charAt(i - 1) != '[')){
                String prev = name.substring(0, i);
                String next = name.substring(i);
                String result = checkColor(next);

                name = prev + result;
            }
        }

        StringBuilder result = new StringBuilder();
        int curChar = 0;
        while(curChar < name.length() && result.toString().getBytes(Strings.utf8).length < maxNameLength){
            result.append(name.charAt(curChar++));
        }
        return result.toString();
    }
on `public class NetServer implements ApplicationListener`
(NetServer.java:38).
Frame: the arc Colors table is live world state and maxNameLength is
a Vars constant (Vars.java:113, 40); the frame supplies the name ->
alpha map (colors) and the limit already read -- GD only applies the
trim/strip/truncate steps. The bracket loop calls the sibling
checkColor of this same slice -- GD fixName calls the GD checkColor
directly. The truncation limit counts UTF-8 BYTES of the result so
far, checked before each appended char.
GD home: SourceNetState.gd (EXISTING -- inserted after
source_net_server_invalid_state, Java order: fixName 1145 before
checkColor 1169, both after invalid 667) (canonical-only -- NetServer
lives in core/, nothing mirrors into the type
JSONs).

The slice is CLEAN -- no twin-register: main
thread verified at HEAD 6f085ab3 (2026-12-10)
that both java_methods are 0-hit in the ledger
(whitespace-normalized), the distinctive body
literals are 0-hit in every slice's exact_exprs,
the registry has no sibling symbol for either
method and both GD symbols are 0-hit before this
slice. The generic one-liner `return
result.toString();` is shared with N2656
(MapLocales.getFormatted, a different method) --
not a twin (the pair decides, the N2493
precedent; the N2655 `return new String(bytes,
charset);` pair decision is the same shape).

Bundled-slice note: this script registers ONLY
NetServer.fixName(String). The sibling checkColor
has its own register script and merges into the
SAME N2669 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ",
the N1800/N2585 precedent); the merge is
idempotent and order preserving, so the scripts
run in bundle order and any single run leaves
the entry coherent.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/NetServer.java'
PROOF = '/root/C08NetServerFixNameProof'
OWNER = 'SourceNetState.source_net_server_fix_name_state'
TESTS = ['test_c08_net_server_fix_name_registration', 'test_all_c08_net_server_fix_name_input_evidence_is_exact', 'test_net_server_fix_name_state', 'test_reference_graph_and_actual_c08_net_server_fix_name']
# The slice sources the N2669 test checks exact_exprs
# against -- every expr in EXACT_EXPRS below must appear verbatim
# in one of these files.
SLICE_SOURCES = [
    'core/src/mindustry/core/NetServer.java',
]
DECL = '    public String fixName(String name){'
TRIM = '        name = name.trim().replace("\\n", "").replace("\\t", "");'
LONE = '        if(name.equals("[") || name.equals("]")){'
EMPTY = '            return "";'
LOOP = '        for(int i = 0; i < name.length(); i++){'
BRACKET = "            if(name.charAt(i) == '[' && i != name.length() - 1 && name.charAt(i + 1) != '[' && (i == 0 || name.charAt(i - 1) != '[')){"
PREV = '                String prev = name.substring(0, i);'
NEXT = '                String next = name.substring(i);'
CALL = '                String result = checkColor(next);'
REJOIN = '                name = prev + result;'
BUILDER = '        StringBuilder result = new StringBuilder();'
CUR = '        int curChar = 0;'
TRUNC = '        while(curChar < name.length() && result.toString().getBytes(Strings.utf8).length < maxNameLength){'
APPEND = '            result.append(name.charAt(curChar++));'
RETURN = '        return result.toString();'
EXACT_EXPRS = [
    DECL,
    TRIM,
    LONE,
    EMPTY,
    LOOP,
    BRACKET,
    PREV,
    NEXT,
    CALL,
    REJOIN,
    BUILDER,
    CUR,
    TRUNC,
    APPEND,
    RETURN,
    'public class NetServer implements ApplicationListener{',
]
JAVA_METHOD = 'NetServer.fixName(String)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script --
# the N2416 list had ballooned with other families'
# entries). Exactly 5 entries.
DEFERRED = [
    'NetServer.fixName(String) Windows Godot proof -- debt in GOAL.md section 5: the N2669 proof runs headless on Linux here and waits for a Windows Godot run.',
    'NetServer.fixName(String) is CLEAN, verified by the main thread (2026-12-10, HEAD 6f085ab3): java_method 0-hit (whitespace-normalized), the distinctive body literals 0-hit in ledger exact_exprs, the registry has no sibling symbol and the GD symbol is 0-hit. No twin-register needed. The generic one-liner `return result.toString();` is shared with N2656 (MapLocales.getFormatted, a different method) -- not a twin (the pair decides, the N2493 precedent).',
    'Frame (C8-31 SLOT-B1): the arc Colors table is live world state and maxNameLength is a Vars constant (Vars.java:113, 40); the frame supplies the name -> alpha map (colors) and the limit already read -- GD only applies the trim/strip/truncate steps. The bracket loop calls the sibling checkColor of this same slice -- GD fixName calls the GD checkColor directly.',
    'Bundled-slice note: this script registers ONLY NetServer.fixName(String). The sibling checkColor has its own register script and merges into the SAME N2669 ledger entry (combined java_method / godot_owner / runtime_proof joined with "; ", the N1800/N2585 precedent); the merge is idempotent and order preserving, so the scripts run in bundle order and any single run leaves the entry coherent.',
    'Java String.trim() removes chars <= U+0020 from both ends; GD strip_edges() removes whitespace -- they agree on ASCII names, which the proof pins. The truncation limit counts UTF-8 BYTES of the result so far (GD to_utf8_buffer().size()); Java charAt() counts UTF-16 units and GD length() counts Unicode chars -- they agree on BMP text; astral-plane names are out of frame. The bracket loop mutates `name` while iterating and re-reads its length every step -- GD keeps the same while-loop shape, including re-reading the mutated string.',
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
        'name': a('String', DECL, 'The raw player name to clean (NetServer.java:1145): trimmed, stripped of newlines/tabs and transparent color tags, then truncated.'),
        'colors': a('Dictionary', CALL, 'The arc Colors name -> alpha map the frame read (NetServer.java:1156): used by the sibling checkColor call on each bracketed tag.'),
        'max_name_length': a('int', TRUNC, 'The Vars.maxNameLength limit the frame read (NetServer.java:1163, Vars.java:113 = 40): the truncation cap in UTF-8 bytes.'),
    }
    method_outputs = {
        'result': a('String', RETURN, 'The cleaned name (NetServer.java:1166): "" for a lone bracket, else the trimmed/stripped name truncated to the byte limit -- a real String.'),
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
        ('N2669', OWNER, 'source_net_server_fix_name_state', JAVA_FILE, 'mindustry.core.NetServer', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed NetServer.fixName(String) state from NetServer.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed NetServer.fixName(String) state from NetServer.java.'))
        all_names.extend(names)

    # The N2669 ledger entry is shared by the two bundled
    # methods: merge this method's data into whatever the
    # sibling script already registered (idempotent --
    # re-running a script changes nothing).
    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2669', {})
    source_symbols.upsert_source_slice(GODOT, 'N2669', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.NetServer'),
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
