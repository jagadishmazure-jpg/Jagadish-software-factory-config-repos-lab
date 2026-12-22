"""Parse a small, safe YAML-like subset: maps, lists of maps, scalars, [a, b].
Not full YAML: no anchors, tags, multiline strings, or flow maps."""
class ConfigError(ValueError): pass
def _scalar(raw):
    raw=raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner=raw[1:-1].strip()
        return [] if not inner else [_scalar(x) for x in inner.split(",")]
    if len(raw)>=2 and raw[0]==raw[-1] and raw[0] in chr(34)+chr(39):
        return raw[1:-1]
    if raw in ("true","True"): return True
    if raw in ("false","False"): return False
    if raw in ("null","~",""): return None
    try: return int(raw)
    except ValueError: pass
    try: return float(raw)
    except ValueError: pass
    return raw
def parse_config(text):
    lines=[]
    for no,raw in enumerate(text.splitlines(),1):
        if chr(9) in raw: raise ConfigError(f"line {no}: tabs are not allowed, use spaces")
        stripped=raw.strip()
        if not stripped or stripped.startswith("#"): continue
        lines.append((len(raw)-len(raw.lstrip(" ")),stripped,no))
    if not lines: raise ConfigError("config is empty")
    pos=[0]
    def peek(): return lines[pos[0]] if pos[0]<len(lines) else None
    def parse_block(indent):
        first=peek()
        if first is None or first[0]<indent: return None
        return parse_list(indent) if first[1].startswith("- ") else parse_map(indent)
    def parse_map(indent):
        out={}
        while True:
            cur=peek()
            if cur is None or cur[0]!=indent or cur[1].startswith("- "): break
            if ":" not in cur[1]: raise ConfigError(f"line {cur[2]}: expected key: value")
            key,_,rest=cur[1].partition(":"); key=key.strip(); rest=rest.strip()
            if not key: raise ConfigError(f"line {cur[2]}: empty key")
            if key in out: raise ConfigError(f"line {cur[2]}: duplicate key {key}")
            pos[0]+=1
            if rest: out[key]=_scalar(rest)
            else:
                nxt=peek(); out[key]=parse_block(nxt[0]) if nxt and nxt[0]>indent else None
        return out
    def parse_list(indent):
        out=[]
        while True:
            cur=peek()
            if cur is None or cur[0]!=indent or not cur[1].startswith("- "): break
            item_text=cur[1][2:].strip(); pos[0]+=1
            if ":" in item_text and not item_text.startswith("["):
                key,_,rest=item_text.partition(":")
                item={key.strip(): _scalar(rest.strip()) if rest.strip() else None}
                nxt=peek()
                if nxt and nxt[0]>indent:
                    more=parse_block(nxt[0])
                    if isinstance(more,dict): item.update(more)
                    else: raise ConfigError(f"line {cur[2]}: list item fields must be a map")
                out.append(item)
            else: out.append(_scalar(item_text))
        return out
    result=parse_block(lines[0][0])
    if pos[0]!=len(lines): raise ConfigError(f"line {lines[pos[0]][2]}: unexpected indentation")
    if not isinstance(result,dict): raise ConfigError("top level must be a map")
    return result
def parse_markdown_sections(text):
    sections={}; current=None
    for raw in text.splitlines():
        if raw.startswith("## "):
            current=raw[3:].strip()
            if not current: raise ConfigError("empty markdown heading")
            if current in sections: raise ConfigError(f"duplicate section: {current}")
            sections[current]=[]
        elif current is not None: sections[current].append(raw)
    return {k:chr(10).join(v).strip() for k,v in sections.items()}
