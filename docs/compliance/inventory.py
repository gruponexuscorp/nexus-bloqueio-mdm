#!/usr/bin/env python3
"""Offline privacy inventory leads; emits locations, never matched source text."""
import argparse
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

RULES = {
    'tracking': r'googletagmanager|google-analytics|gtag\s*\(|fbq\s*\(|posthog|hotjar|mixpanel|firebase_analytics',
    'browser_storage': r'document\.cookie|localStorage|sessionStorage|indexedDB|set-cookie',
    'mobile_permissions': r'ACCESS_(FINE|COARSE|BACKGROUND)_LOCATION|READ_CONTACTS|READ_CALL_LOG|RECORD_AUDIO|android\.permission\.CAMERA',
    'sensitive_fields': r'\b(cpf|biometria|biometric|diagnostico|diagnóstico|medical|health_data|latitude|longitude)\b',
    'external_services': r'api\.groq\.com|api\.openai\.com|supabase\.co|googleapis\.com|evolution.?api|multiapi|sentry',
    'authorization': r'row level security|create\s+policy|security\s+definer|service_role|signedUrl|createSignedUrl',
    'retention': r'\b(retention|retencao|retenção|expires_at|legal_hold|delete_after)\b',
    'legal_controls': r'privacidade|privacy.policy|consentimento|consent|reembolso|refund|cancel.subscription',
}
PATTERNS = {key: re.compile(value, re.I) for key, value in RULES.items()}
EXTENSIONS = {'.py', '.js', '.jsx', '.ts', '.tsx', '.dart', '.kt', '.java', '.xml', '.html', '.sql', '.json', '.yaml', '.yml', '.toml', '.swift', '.go', '.rs', '.vue', '.svelte', '.gradle', '.properties', '.cs', '.rb', '.php'}
EXCLUDED = {'.git', 'node_modules', 'vendor', 'dist', 'build', '.dart_tool', '.next', 'coverage', '.venv'}
MAX_BYTES = 2_000_000


def scan(root):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError('root must be a directory')
    paths = subprocess.check_output(['git', '-C', str(root), 'ls-files', '-z', '--cached'], stderr=subprocess.DEVNULL).split(b'\0')
    report = {'schema_version': 1, 'scope': 'tracked working-tree files; static leads only', 'files_read': 0, 'skipped': [], 'findings': []}
    for raw in sorted(set(paths)):
        if not raw:
            continue
        rel = Path(os.fsdecode(raw))
        if rel.is_absolute() or '..' in rel.parts or EXCLUDED.intersection(rel.parts) or rel.parts[:2] == ('docs', 'compliance'):
            continue
        if rel.suffix.lower() not in EXTENSIONS or rel.name.startswith('.env') or rel.name in {'package-lock.json', 'pnpm-lock.yaml', 'yarn.lock', 'pubspec.lock'}:
            continue
        try:
            path = root / rel
            if any((root.joinpath(*rel.parts[:i])).is_symlink() for i in range(1, len(rel.parts) + 1)) or not path.is_file() or not path.resolve().is_relative_to(root):
                report['skipped'].append({'path': str(rel), 'reason': 'unsafe_or_missing'})
                continue
            with path.open('rb') as handle:
                blob = handle.read(MAX_BYTES + 1)
            if len(blob) > MAX_BYTES:
                report['skipped'].append({'path': str(rel), 'reason': 'size_limit'})
                continue
            content = blob.decode('utf-8-sig')
        except (OSError, UnicodeError):
            report['skipped'].append({'path': str(rel), 'reason': 'unreadable_or_non_utf8'})
            continue
        report['files_read'] += 1
        for number, line in enumerate(content.splitlines(), 1):
            for category, pattern in PATTERNS.items():
                if pattern.search(line):
                    report['findings'].append({'path': str(rel), 'line': number, 'category': category})
    return report


def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        subprocess.run(['git', 'init', '-q', tmp], check=True)
        (root / 'app.js').write_text('gtag("secret-test-value");\nlocalStorage.setItem("x", "y");\n', encoding='utf-8')
        (root / 'schema.sql').write_text('alter table t enable row level security;\n', encoding='utf-8')
        (root / 'untracked.js').write_text('fbq("x")', encoding='utf-8')
        (root / '.env.json').write_text('{"cpf":"secret-test-value"}', encoding='utf-8')
        (root / 'docs/compliance').mkdir(parents=True)
        (root / 'docs/compliance/check.py').write_text('consentimento', encoding='utf-8')
        (root / 'linked.js').symlink_to(root / 'untracked.js')
        subprocess.run(['git', '-C', tmp, 'add', 'app.js', 'schema.sql', '.env.json', 'docs/compliance/check.py', 'linked.js'], check=True)
        report = scan(root)
        checks = [report['files_read'] == 2,
                  len(report['findings']) == 3,
                  {f['category'] for f in report['findings']} == {'tracking', 'browser_storage', 'authorization'},
                  not any(f['path'] == 'untracked.js' for f in report['findings']),
                  not any(f['path'] == '.env.json' for f in report['findings']),
                  not any(f['path'].startswith('docs/compliance') for f in report['findings']),
                  any(f['path'] == 'linked.js' and f['reason'] == 'unsafe_or_missing' for f in report['skipped']),
                  'secret-test-value' not in json.dumps(report),
                  scan(root) == report]
        if not all(checks):
            raise RuntimeError(f'self-test failed: {checks}')
        print(f'{len(checks)}/{len(checks)} self-test checks passed')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        try:
            print(json.dumps(scan(args.root), ensure_ascii=True, indent=2))
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            parser.exit(1, f'inventory failed: {type(exc).__name__}\n')


if __name__ == '__main__':
    main()
