import xmltodict

def parseXML(xmlNota: str):
    with open (xmlNota, "rb") as xmlNota:
        notaParse = xmltodict.parse(xmlNota)

    return (
        notaParse
        .get("nfeProc",{})
        .get("NFe",{})
        .get("infNFe",{})
    )
    