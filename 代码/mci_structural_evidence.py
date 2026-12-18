"""Path-independent syntax clues; never invent a filename or a semantic proof."""
from __future__ import annotations

import json
import re

from mci_diff_evidence import changed_text


def edits(block):
    lines = block['text'].splitlines()
    return ([s[1:] for s in lines if s.startswith('-') and not s.startswith('---')],
            [s[1:] for s in lines if s.startswith('+') and not s.startswith('+++')])


def syntax_role(block):
    """Return an auditable content role, NOT a supporting/independent verdict.

    A fenced example is documentation even when it contains executable syntax.
    Arbitrary JSON, comments, or shared words are deliberately insufficient.
    """
    text = changed_text(block['text'])
    visible = '\n'.join(s[1:] if s.startswith(('+', '-', ' ')) else s
                        for s in block['text'].splitlines())
    old, new = edits(block)
    if re.search(r'(?m)^\s*```', visible):
        return 'documentation'
    if (re.search(r'(?m)^\s*FROM\s+\S+', text)
            and re.search(r'(?m)^\s*(?:RUN|CMD|ENTRYPOINT|COPY)\s+\S+', text)):
        return 'container'
    if re.search(r'(?m)^#!.*(?:bash|/sh|pwsh)', text) and re.search(r'\b(?:curl|wget|tar|chmod|Invoke-WebRequest)\b', text):
        return 'installer'
    if re.search(r'(?m)^#{1,6}\s+\w', text) and not re.search(r'(?m)^\s*(?:def|function|const|let|export|import)\b', text):
        return 'documentation'
    if re.search(r'(?m)^\s*(?:testMatch|testEnvironment|coverageThreshold|collectCoverage)\s*:', text):
        return 'test_configuration'
    if re.search(r'\$\{\{\s*(?:github\.|secrets\.|matrix\.)', visible) and re.search(r'(?m)^\s*(?:jobs|steps|run|env|[A-Z_]{4,})\s*:', visible):
        return 'workflow'
    if re.search(r'"(?:sdk|msbuild-sdks|runtimes)"\s*:', text) and re.search(r'"(?:version|rollForward|dotnet)"\s*:', text):
        return 'build_configuration'
    if re.search(r'\b(?:input_tokens|prompt_tokens|output_tokens)\b', text) and re.search(r'[a-f0-9]{24,}', text):
        return 'cache'
    if (any(s.strip() for s in old + new)
            and all(not s.strip() or s.lstrip().startswith(('//', '#')) for s in old + new)
            and re.search(r'@Test\b|@Suite\b|\b(?:describe|it|test)\s*\(', visible)):
        return 'test_annotation'
    if re.search(r'\b(?:integrity|resolution)\s*[":]|node_modules/|^github\.com/\S+\s+v\S+\s+h1:', text, re.M):
        return 'resolver_metadata'
    if (re.search(r'[\"\']use strict[\"\']\s*;', text)
            and re.search(r'Object\.defineProperty\(exports,\s*[\"\']__esModule[\"\']', text)
            and re.search(r'\bexports\.\w+\s*=', text)):
        # This is an emission-format clue, not proof that the module has no
        # independent behavior. Every block still needs a supporting witness.
        return 'module_emission'
    # BOM-only or type-checker-comment-only edits are syntactically verifiable
    # cleanup. Preserve ALL other content, including spaces inside literals.
    clean = lambda s: re.sub(r'\s+#\s*(?:type:\s*ignore\[[^\]]+\]|noqa:\s*[A-Z0-9, ]+)\s*$', '', s.lstrip('\ufeff'))
    if old and new and old != new and [clean(s) for s in old] == [clean(s) for s in new]:
        return 'annotation_cleanup'
    # Complete artifact records with no arbitrary extra settings.
    try:
        artifact = json.loads('\n'.join(new or old))
    except (ValueError, TypeError):
        artifact = None
    if isinstance(artifact, list) and artifact and all(isinstance(v, dict) and set(v) == {'name', 'type'}
            and isinstance(v['name'], str) and v['type'] in (1, 2) for v in artifact):
        return 'artifact_listing'
    return ''


def symbols(block):
    """Exact declarations and uses (no camel-case topic-token similarity)."""
    text = re.sub(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|`(?:\\.|[^`\\])*`', '', block['text'])
    text = re.sub(r'(?m)(?://|#).*$', '', text)
    declaration = re.compile(r'\b(?:def|func|function|class|interface|struct|type|const|enum|Функция|Процедура)\s+([^\W\d]\w*)')
    defined = {s for s in declaration.findall(text) if len(s) >= 4}
    for imports in re.findall(r'\bimport\s+(?:type\s+)?\{([^}]+)\}\s+from\b', text, re.S):
        defined.update(re.findall(r'\b[A-Za-z_]\w*\b', re.sub(r'(?m)^[+-]', '', imports)))
    defined.update(re.findall(r'(?m)^[+\- ]?\s*(?:(?:static|public|private|internal|protected|async|inline)\s+)*(?:[A-Za-z_][\w:<>,*?]*\s+){1,3}([A-Za-z_]\w*)\([^;\n]*\)\s*\{', text))
    # Keep domain-specific identifiers; common syntax identifiers do not form
    # graph edges. Declarations must exist at one end of every symbol edge.
    generic = {'self', 'this', 'value', 'values', 'data', 'result', 'options', 'config',
               'test', 'main', 'string', 'object', 'error', 'Error', 'None', 'true', 'false',
               'React', 'Assert', 'require', 'module', 'exports', 'default', 'return'}
    used = {s for s in re.findall(r'(?<![\w])[^\W\d]\w*', text) if len(s) >= 4 and s not in generic}
    return defined - generic, used
