import re
from typing import Optional

class Simplifier:
    """Rule-based simplifier with transformer-ready hooks.

    - _rule_simplify: deterministic fallback suitable for offline use
    - transform_simplify: placeholder to call a transformer model when available
    """
    def __init__(self, use_transformer: bool=False, transformer_model: Optional[object]=None):
        self.use_transformer = use_transformer
        self.transformer_model = transformer_model

    def _rule_simplify(self, text: str, lang: str='en') -> str:
        text = (text or '').strip()
        if not text:
            return ''

        # Basic replacements for common domain jargon (extendable)
        replacements = {
            r'\bantipyretic\b': 'fever medicine',
            r'\bhypertension\b': 'high blood pressure',
            r'\bPCR\b': 'lab test',
            r'\bimmunization\b': 'vaccination',
            r'\bmalnourished\b': 'very underweight',
        }
        for pattern, repl in replacements.items():
            text = re.sub(pattern, repl, text, flags=re.I)

        # Break long sentences into short actionable sentences
        pieces = re.split(r'(?<=[.!?])\s+', text)
        short = []
        for p in pieces:
            p = p.strip()
            if len(p) > 120:
                parts = [s.strip() for s in re.split(r',|;| - ', p) if s.strip()]
                short.extend(parts)
            else:
                short.append(p)

        # Heuristic: convert conditional instructions to step form
        out = []
        for s in short:
            s = re.sub(r'^(If )', 'Step: If ', s, flags=re.I)
            s = re.sub(r'\bshould\b', 'should (recommended)', s, flags=re.I)
            out.append(s.strip())

        result = ' '.join(out)
        # Limit length for SMS/IVR and remove extra whitespace
        return re.sub(r'\s+', ' ', result)[:480]

    def transform_simplify(self, text: str, lang: str='en') -> str:
        # Placeholder: integrate transformer model here (T5/mT5)
        if self.transformer_model:
            try:
                return self.transformer_model.summarize(text)
            except Exception:
                return self._rule_simplify(text, lang=lang)
        return self._rule_simplify(text, lang=lang)

    def simplify(self, text: str, lang: str='en') -> str:
        if self.use_transformer and self.transformer_model:
            return self.transform_simplify(text, lang=lang)
        return self._rule_simplify(text, lang=lang)
