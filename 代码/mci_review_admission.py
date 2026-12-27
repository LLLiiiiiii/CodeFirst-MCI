"""Shared lexical anchors for the local review-value gate.

An anchor only locates a subject; it does not establish an unresolved relation.
"""

from __future__ import annotations

import re
import unicodedata



_GENERIC = set("""a an the and or to of for in on at by as with from into is are
be been being this that these those it its not no all only using use uses used
add adds added adding remove removes removed removing update updates updated
change changes changed changing fix fixes fixed support supports implement
implementation refactor code file files test tests new old function method
class type result output value data return returns specific correct improve
position order before after first last start end via through now should must
does do can instead make ensure mechanism behavior error warning debug info
serialize deserialize convert encode decode parse load store fetch read write
line lines true false none null def const let var public private static void
int string bool boolean object array list dict tuple schema parameter option
""".split())


def _objects(text: str) -> set[str]:
    text = unicodedata.normalize("NFKC", text)
    tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]*", text)
    words = {t.casefold() for t in tokens}
    for token in tokens:
        words.update(t.casefold() for t in re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])", token))
    return {w for w in words if len(w) >= 3 and w not in _GENERIC}
