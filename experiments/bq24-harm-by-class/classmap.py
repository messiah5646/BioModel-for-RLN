"""BQ24 class map (fixed in PREREG-BQ24 before any AE count is read). Keyword -> mechanism class, matched on
intervention names and event-group titles (lower case)."""
CLASSES = {
 "b_depletion": ["rituximab", "ocrelizumab", "obinutuzumab", "ianalumab", "inebilizumab", "obexelimab", "cd19", "cd20", "car-t", "car t"],
 "baff_april": ["belimumab", "tabalumab", "blisibimod", "atacicept", "telitacicept", "ly2127399", "a-623", "baff"],
 "costim_cd40": ["abatacept", "dapirolizumab", "iscalimab", "cfz533", "bi 655064", "bi655064", "frexalimab", "dazodalibep", "cd40"],
 "interferon": ["anifrolumab", "sifalimumab", "rontalizumab", "ifnar", "interferon", "litifilimab", "biib059", "daxdilimab"],
 "jak_tyk2_btk": ["baricitinib", "tofacitinib", "upadacitinib", "deucravacitinib", "bms-986165", "fenebrutinib", "evobrutinib", "elsubrutinib", "orelabrutinib", "cenerimod"],
 "plasma_cell": ["bortezomib", "zetomipzomib", "kzr-616", "daratumumab", "proteasome"],
 "calcineurin": ["voclosporin", "tacrolimus", "cyclosporin"],
 "complement": ["ravulizumab", "eculizumab", "iptacopan", "alxn2050", "pegcetacoplan", "avacopan"],
 "cytokine_other": ["ustekinumab", "guselkumab", "secukinumab", "tocilizumab", "il-6", "ly3471851", "biib023", "alx-0061", "vobarilizumab", "low-dose il-2", "interleukin-2"],
}
CONTROL = ["placebo", "standard of care", "standard therapy", "soc", "control"]
def cls_of(text):
    t = text.lower(); hits = [c for c, ks in CLASSES.items() if any(k in t for k in ks)]
    return hits[0] if len(hits) == 1 else (None if not hits else "multi")
def is_control(title):
    t = title.lower(); return any(k in t for k in CONTROL) and cls_of(t) in (None,)
