import re
from patterns.patternsPedido import PATTERN_PEDIDO

def extrairPedidoSolicitação(paginas: list[str]):
    pedidos = set()

    for pagina in paginas:
        match = re.search(
            r"Nº\s*Contrato/Pedido:\s*([0-9\s\/]+)",
            pagina,
            re.IGNORECASE
        )

        if match:
            blocos = match.group(1)

            # separa por "/" e limpa espaços
            for p in blocos.split("/"):
                p = p.strip()
                if p.isdigit():
                    pedidos.add(p)

    return list(pedidos)

def extrairPedidosSmarkets(paginas: list[str]):
    pedidos = set()

    for pagina in paginas:
        matches = re.findall(r"PEDIDO\s+SMARKETS[\s\S]*?(\b2\d{5}\b)", pagina, re.MULTILINE)
        pedidos.update(matches)

    return list(pedidos)