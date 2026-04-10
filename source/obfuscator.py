import random
import re

def obfuscate_payload(payload: str, obfuscation_type: str, module: str) -> str:
    if obfuscation_type == "case": return case_variation(payload)
    elif obfuscation_type == "whitespace": return whitespace_obfuscation(payload)
    elif obfuscation_type == "comment": return comment_obfuscation(payload, module)
    else: return payload

def case_variation(payload: str) -> str:
    return ''.join(random.choice([c.upper(), c.lower()]) for c in payload)

def whitespace_obfuscation(payload: str) -> str:
    # Insert random spaces or tabs before/after certain characters
    result = []
    for ch in payload:
        if random.random() < 0.2 and ch not in '\'"': result.append(random.choice([' ', '\t', '  ']))
        result.append(ch)
        if random.random() < 0.1: result.append(random.choice([' ', '\t']))
    return ''.join(result)

def comment_obfuscation(payload: str, module: str) -> str:
    if module == "sqli":
        # Insert random MySQL inline comments /**/ between keywords
        keywords = ['SELECT', 'UNION', 'WHERE', 'AND', 'OR', 'FROM', 'INSERT', 'UPDATE', 'DELETE']
        for kw in keywords:
            if kw in payload.upper():
                # Replace with comment-inserted version
                pattern = re.compile(rf'\b{kw}\b', re.IGNORECASE)
                payload = pattern.sub(lambda m: f"{m.group(0)}/*{random.randint(100000,999999)}*/", payload)
        return payload
    elif module == "xss":
        # Insert HTML comments <!-- --> or JS comments //
        if random.choice([True, False]): return f"<!--{payload}-->"
        else:
            return payload.replace("<script", "<script//").replace("</script", "</script//")
    elif module == "cmdi":
        # Insert # comments for Linux, rem for Windows
        if random.random() < 0.5:
            return f"{payload} # {random.choice(['comment', 'obfuscated'])}"
        else: return payload
    else: return payload
