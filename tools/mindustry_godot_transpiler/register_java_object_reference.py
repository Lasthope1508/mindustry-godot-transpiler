"""Zero-credit default Object identity prerequisite for Windows-owned logic.

No VM class/family, Arc Structs helper, or existing exception skeleton is changed.
This does not allocate a Mindustry slice or claim general virtual equals support.
"""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / 'godot-mindustry/src/generated/source_symbol_registry.json'
KEY = 'java_object_reference.generated_identity_prerequisite'
SOURCE_HASH = '4fb9d1f78f3d6dcdd8b206580d7bdeec30cb3560cc0c4c97690bbc09c99887f6'


def validate_source_authority(raw, pin):
    expected = record()['source_pin']
    if pin != expected or hashlib.sha256(raw).hexdigest() != SOURCE_HASH:
        raise ValueError('Object.java source or independent pin changed')
    text = raw.decode('utf8')
    declaration = '    public boolean equals(Object obj) {\n        return (this == obj);\n    }'
    if text.count(declaration) != 1:
        raise ValueError('selected Object identity body changed')


def record():
    return dict(status='generated', godot_owner='JavaObjectReference',
        godot_symbol='JavaObjectReference.java_invoke_equals__java_lang_Object',
        runtime_path='src/runtime/JavaObjectReference.gd', source_method_credit=0,
        java_expr='OpenJDK Object.equals(Object obj): return (this == obj);',
        source_pin=dict(artifact='Microsoft OpenJDK 17.0.19.10-hotspot lib/src.zip',
            path='java.base/java/lang/Object.java', line=162,
            sha256='4fb9d1f78f3d6dcdd8b206580d7bdeec30cb3560cc0c4c97690bbc09c99887f6',
            declaration='public boolean equals(Object obj)', expression='return (this == obj);'),
        tests=['test_java_object_reference'], runtime_proof='/root/JavaObjectReferenceNativeProof',
        generated_adapter_api={
            'java_invoke_equals__java_lang_Object(_args: Array)': 'Selected default identity operation returns NORMAL_VALUE(boolean); rejects non-reference host arguments/incorrect arity through a distinct infrastructure carrier.'},
        generated_adapter_state={
            'JAVA_QUALIFIED_NAME': 'Source class identity metadata, never receiver-admission authority.',
            'SOURCE_ARTIFACT': 'Pinned source provenance only.',
            'SOURCE_SHA256': 'Pinned Object.java source checksum only.'},
        generated_adapter_temporaries={'_args': 'Physical one-source-argument array.', 'obj': 'Exact nullable source Object parameter reference.'},
        pending_domains=['Closed production virtual equals admission and class hierarchy',
            'String and boxed primitive reference construction/equals',
            'Structs.eq and ConditionOp caller lowering',
            'Other java.lang.Object methods and full Java object allocation lifecycle'],
        acceptance_scope='Default Object reference identity plus direct synthetic inheritance/override/THROW witnesses only. No complete Object class, arbitrary receiver admission, String/boxing, Structs.eq or ConditionOp claim.',
        rule='Use native reference identity, never Dictionary/deep/value equality or type markers. No new source state. Existing exception skeletons and VM runtime/class owners are untouched; the new adapter is a narrow prerequisite for the accepted Windows logic scope.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    parser.add_argument('--jdk-source-zip', type=Path,
                        help='Optional exact pinned OpenJDK source archive; no implicit other-checkout lookup')
    args = parser.parse_args()
    original = REGISTRY.read_text(encoding='utf8')
    data = json.loads(original)
    expected = record()
    if args.jdk_source_zip:
        import zipfile
        with zipfile.ZipFile(args.jdk_source_zip) as archive:
            validate_source_authority(archive.read(expected['source_pin']['path']), expected['source_pin'])
    if KEY in data['symbols']:
        assert data['symbols'][KEY] == expected, 'refuse to overwrite existing registration'
    else:
        assert not args.verify, 'Object reference registration missing'
        end = original.rfind('\n  },')
        assert end > 0
        extra = json.dumps({KEY: expected}, ensure_ascii=False, indent=2)[2:-2]
        updated = original[:end] + ',\n' + '\n'.join('  ' + line for line in extra.splitlines()) + original[end:]
        parsed = json.loads(updated)
        assert parsed['symbols'].pop(KEY) == expected and parsed == data
        REGISTRY.write_text(updated, encoding='utf8', newline='\n')
    print('Default Object identity prerequisite registered; 0 Mindustry methods credited.')


if __name__ == '__main__':
    main()
