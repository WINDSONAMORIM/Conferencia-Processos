import fitz
from patterns.patternsComprovante import PATTERNS_VALOR
import re
from patterns.patternsPedido import PATTERN_PEDIDO

def parsePDF(pdfProcesso):
    paginas = []
    
    with fitz.open(pdfProcesso) as pdf:
        for pagina in pdf:
            texto = pagina.get_text("text")
            paginas.append(texto)
            
    return paginas       

def extrair_valor_comprovante(texto: str) -> float | None:

    for pattern in PATTERNS_VALOR:
        match = re.search(pattern, texto, re.IGNORECASE)

        if match:
            valor = match.group(1)

            valor = valor.replace(".", "").replace(",", ".")

            return float(valor)

    return None 

def extrair_pedidos(texto: str) -> list[str]:
    return re.findall(PATTERN_PEDIDO, texto)