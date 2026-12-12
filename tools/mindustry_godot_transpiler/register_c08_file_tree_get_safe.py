"""FileTree.get(String, boolean) register (N2719, bundled).

FileTree.get(String, boolean) (core/src/mindustry/core/FileTree.java) is one of the six bundled
methods of N2719 (batch C8-48, C8-35 SLOT-B5, Tier B, CANONICAL-ONLY).
Frame (draft C8-35 SLOT-B5): the files Dictionary, the safe flag and whether Core.files is null, precomputed; GD runs the exact branch order (stored exact, stored slash-prefixed, headless Fi.get only when Core.files is null and safe is false, else internal) and returns the descriptor path plus the branch kind (stored/headless/internal). FileTree.get(String) and resolve(String) were already ported in N2628 and are not re-registered.

NOT a twin-register: java_method `FileTree.get(String, boolean)` is 0-hit in the ledger (exact,
shorthand and raw-type forms checked, overloads distinguished) and every distinctive body line is
0-hit in ledger exact_exprs, so the decl+body pair is clean. The registry
has 0 `source_file_tree_get_safe_state` symbols before this slice. No twin-register needed.
The class line is decl-share, not a body twin. Slice sources
for the method itself: core/src/mindustry/core/FileTree.java.

Bundled-slice note: this script registers ONLY FileTree.get(String, boolean). The other
five methods of N2719 (FileTree.addFile(String, Fi); FileTree.clear(); Maps.addDefaultOres(Seq<GenerateFilter>); GenerateFilter.GenerateInput.set(int, int, Block, Block, Block, long); GenerateFilter.GenerateInput.set(Tile)) have their own register scripts
and merge into the SAME N2719 ledger entry (combined java_method /
godot_owner / runtime_proof joined with "; ", the N1800/N1999
precedent); the merge is idempotent and order preserving, so the
scripts run in draft order. CANONICAL-ONLY: no java_source is under
/type/, so NO mirror contract is created in the type
JSONs for this bundle.
"""
import json
import sys
from pathlib import Path

from mindustry_port import source_ssot, source_symbols
from register_liquid_consumer_hydration import backed

ROOT = Path(__file__).resolve().parents[2]
GODOT = ROOT / 'godot-mindustry'
JAVA_FILE = 'core/src/mindustry/core/FileTree.java'
PROOF = '/root/C08FileTreeGetSafeProof'
OWNER = 'SourceFileTreeState.source_file_tree_get_safe_state'
TESTS = ['test_c08_file_tree_get_safe_registration', 'test_all_c08_file_tree_get_safe_input_evidence_is_exact', 'test_file_tree_get_safe_state', 'test_reference_graph_and_actual_c08_file_tree_get_safe']
SLICE_SOURCES = ['core/src/mindustry/core/FileTree.java']
EXACT_EXPRS = ['    public Fi get(String path, boolean safe){', '        if(files.containsKey(path)){', '            return files.get(path);', '        }else if(files.containsKey("/" + path)){', '            return files.get("/" + path);', '        }else if(Core.files == null && !safe){ //headless', '            return Fi.get(path);', '            return Core.files.internal(path);', 'public class FileTree implements FileHandleResolver{']
JAVA_METHOD = 'FileTree.get(String, boolean)'

# DEFERRED is defined locally (the N2487 lesson: never
# import a DEFERRED list from another register script).
DEFERRED = ['FileTree.get(String, boolean) Windows Godot proof -- debt in GOAL.md section 5: the N2719 proof runs headless on Linux here and waits for a Windows Godot run.', 'FileTree.get(String, boolean) is CLEAN, verified at HEAD 2e374484: java_method `FileTree.get(String, boolean)` is 0-hit in the ledger (exact, shorthand and raw-type forms; overloads distinguished) and every distinctive body line is 0-hit in ledger exact_exprs (generic lines shared with other methods and the class line are decl-share, not twins), so the decl+body pair is clean. No twin-register needed.', 'Frame (draft C8-35 SLOT-B5): the files Dictionary, the safe flag and whether Core.files is null, precomputed; GD runs the exact branch order (stored exact, stored slash-prefixed, headless Fi.get only when Core.files is null and safe is false, else internal) and returns the descriptor path plus the branch kind (stored/headless/internal). FileTree.get(String) and resolve(String) were already ported in N2628 and are not re-registered.', 'The other five methods of the N2719 bundle (FileTree.addFile(String, Fi); FileTree.clear(); Maps.addDefaultOres(Seq<GenerateFilter>); GenerateFilter.GenerateInput.set(int, int, Block, Block, Block, long); GenerateFilter.GenerateInput.set(Tile)) are separate GD functions in the same slice, each with its own register script -- this script ports ONLY FileTree.get(String, boolean).', 'CANONICAL-ONLY bundle (no java_source under /type/): no mirror contract is created in the type JSONs for N2719.']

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
        'files': a('Dictionary', '        if(files.containsKey(path)){', 'The files ObjectMap as a Dictionary of path String to file descriptor path String.'),
        'path': a('String', '    public Fi get(String path, boolean safe){', 'The requested asset path.'),
        'safe': a('bool', '        }else if(Core.files == null && !safe){ //headless', 'The safe flag; safe suppresses the headless Fi.get fallback.'),
        'core_files_null': a('bool', '        }else if(Core.files == null && !safe){ //headless', 'Whether Core.files is null (headless), precomputed.'),
    }
    method_outputs = {
        'file': a('String', '            return files.get(path);', 'The resolved file descriptor path String.'),
        'kind': a('String', '            return Core.files.internal(path);', 'Which branch resolved it: stored, headless or internal.'),
    }
    return method_inputs, method_outputs


def verify():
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
        ('N2719', OWNER, 'source_file_tree_get_safe', JAVA_FILE, 'mindustry.core.FileTree', JAVA_METHOD, method_inputs, method_outputs, True, 'Dictionary'),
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
                symbol = name + '.' + field
                names.append(symbol)
                symbols[symbol] = dict(status='source-backed', godot_owner=owner, godot_symbol=symbol, java_source=meta['java_source'], java_method=method, java_expr=meta['java_expr'], rule=meta['rule'], tests=TESTS, runtime_proof=PROOF)
            source_symbols.upsert_source_state_schema(GODOT, name, dict(status='active', owner=owner, source_slice=sid, keys=keys, runtime_proof=PROOF, rule='Source-backed FileTree.get(String, boolean) state from FileTree.java.'))
        if has_contract:
            source_symbols.upsert_source_api_contract(GODOT, owner, dict(status='active', source_slice=sid, java_source=source, source_method=method, params=[dict(name=k, type=v['type'], schema=prefix + '_input.' + k) for k, v in inputs.items()], return_type=return_type, return_keys=list(outputs), tests=TESTS, runtime_proof=PROOF, rule='Source-backed FileTree.get(String, boolean) state from FileTree.java.'))
        all_names.extend(names)

    ledger = json.loads((GODOT / 'src/generated/source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
    existing = ledger.get('N2719', {})
    source_symbols.upsert_source_slice(GODOT, 'N2719', dict(
        status='done',
        java_source=_merge_combined(existing.get('java_source', ''), JAVA_FILE),
        java_class=_merge_combined(existing.get('java_class', ''), 'mindustry.core.FileTree'),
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
