from serviceXml.XMLParse import parseXML

def valorTotalXML(parsedXML:str):

    infNFe = parseXML(parsedXML)
    cobr = infNFe.get("cobr", {})

    fat = cobr.get("fat", {})
    vlNota = fat.get("vLiq")

    pag = infNFe.get("pag",{})
    detPag = pag.get("detPag", {})
    vPag = detPag.get("vPag")

    if vlNota:
        return float(vlNota)
    
    if vPag:
        return float(vPag)
    
    return None