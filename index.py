import os
from tqdm import tqdm
from pathlib import Path
from tkinter import messagebox
from model.processo import Processo
from servicePdf.PDFParse import parsePDF
from serviceXml.pedidoXML import pedidoXML 
from serviceXml.valorTotalXML import valorTotalXML 
from servicePdf.pedidoPdf import extrairPedidosSmarkets
from servicePdf.pedidoPdf import extrairPedidoSolicitação
from servicePdf.PDFParse import extrair_valor_comprovante

listFolder = Path(r"Y:\01_Documentos Comprobatorios\2026\202606\BANCO_BRASIL\20260617")
pastas = [folder for folder in listFolder.iterdir() if folder.is_dir()]
processos = []

if not listFolder.exists():
   messagebox.showerror("Erro", "Caminho inválido!")
   exit(1)

for folder in tqdm(pastas, desc="Processando processos"):

    if not folder.is_dir():
        continue

    xmls = list(folder.glob("*.xml"))
    if not xmls:
        continue

    valorComprovante = None
    total = None
    pedido_solicitacao = None
    pedidos_smarkets = []
    pedidos_xml = []

    # os.system("cls")
    # msg = "Carregando...:"
    # print(msg)

    for file in folder.iterdir():

        if file.suffix.lower() == ".pdf" and file.name == "Processo.pdf":
            paginas = parsePDF(file)

            comprovante = paginas[0]
            valorComprovante = extrair_valor_comprovante(comprovante)

            pedido_solicitacao = extrairPedidoSolicitação(paginas)
            pedidos_smarkets = extrairPedidosSmarkets(paginas)

        elif file.suffix.lower() == ".xml":
            total = valorTotalXML(str(file))
            pedidos_xml = pedidoXML(str(file))

    matchPedidos = (
        set(pedido_solicitacao) ==
        set(pedidos_smarkets) ==
        set(pedidos_xml)
    )   

    processo = Processo(
        name=folder.name,
        valorPago=valorComprovante,
        valorNota=total,
        pedidos={
            "solicitacao": pedido_solicitacao,
            "smarkets": pedidos_smarkets,
            "xml": pedidos_xml
        },
        matchCompNota=(valorComprovante == total),
        matchPedidos=matchPedidos
    )

    processos.append(processo)    

for processo in processos:
    print(processo)