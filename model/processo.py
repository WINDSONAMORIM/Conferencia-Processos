class Processo:
    def __init__(self, name:str, valorPago:float | None, valorNota:float | None, pedidos: list[str], matchCompNota:bool, matchPedidos: bool):
        self.name = name
        self.valorPago = valorPago
        self.valorNota = valorNota
        self.pedidos = pedidos
        self.matchCompNota = matchCompNota
        self.matchPedidos = matchPedidos

    def __str__(self):
        icon_valor = "✅" if self.matchCompNota else "❌"
        icon_pedido = "✅" if self.matchPedidos else "❌"    

        return (
            f"Processo: {self.name} | "
            f"Valor Pago: {self.valorPago} | "
            f"Valor Nota: {self.valorNota} | "
            f"Pedidos: {self.pedidos} | "
            f"Conferência de Valores: {icon_valor}\n"
            f"Conferência de Pedidos: {icon_pedido}\n"
            f"{'-'*205}\n"
        )    