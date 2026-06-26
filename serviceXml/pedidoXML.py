import re
from serviceXml.XMLParse import parseXML
from patterns.patternsPedido import PATTERN_PEDIDO

def pedidoXML(parsedXML:str):

    infNFe = parseXML(parsedXML)
    infAdic = infNFe.get("infAdic", {})
    infCpl = infAdic.get("infCpl", {})

    pedidos = []

    for pattern in PATTERN_PEDIDO:
        encontrados = re.findall(pattern, infCpl, re.IGNORECASE)
        
        if encontrados:
            pedidos.extend(encontrados)
            
    pedidos = list(dict.fromkeys(pedidos))        

    return pedidos