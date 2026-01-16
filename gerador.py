import random

def gerar_dados_logistica():
    # [ID_Pedido, Valor_Contrato, Nome_Cliente, Regiao]
    vendas_erp = [
        (i, round(random.uniform(500, 5000), 2), f"Cliente_{i}", random.choice(['Norte', 'Sul', 'Leste', 'Oeste']))
        for i in range(100, 200)
    ]
    
    # [ID_Pedido, Status_Entrega, Custo_Frete, Quilometragem]
    # Nota: Alguns pedidos de vendas_erp podem não estar aqui (erro de sistema)
    # E alguns pedidos aqui podem ter custo de frete zerado (erro de sensor)
    entregas_tms = [
        [i, random.choice(['Entregue', 'Pendente', 'Extraviado']), round(random.uniform(50, 300), 2), random.randint(10, 1000)]
        for i in range(100, 195) # Simula que 5 pedidos não foram processados pelo TMS
    ]
    
    return vendas_erp, entregas_tms

vendas_erp1, entregas_tms1 = gerar_dados_logistica()
# [ID_Pedido, Valor_Contrato, Nome_Cliente, Regiao]
# (vendas_erp1)[(100, 2690.6, 'Cliente_100', 'Leste'), (101, 2220.16, 'Cliente_101', 'Norte'),
# [ID_Pedido, Status_Entrega, Custo_Frete, Quilometragem]
# (entregas_tms1) [191, 'Pendente', 56.74, 100], [192, 'Extraviado', 281.24, 659], [193, 'Pendente', 272.13, 633], [194, 'Pendente', 104.96,[(100



dici_entregas = {
    i[0]: {
        "Status_Entrega": i[1],
        "Custo_Frete": i[2],
        "Quilometragem": i[3]
    } 
    for i in entregas_tms1
}







for venda in vendas_erp1: 
    id_pedido, valor, cliente, regiao, = venda
    dados_finais={ 
        "status_entrega": "",
        "custo_frete": (0),
        "quilometragem": (0),
    }

    if id_pedido in dici_entregas:
        dados_finais = dici_entregas[id_pedido]
        
        if dados_finais["Status_Entrega"] == "Entregue":
            dados_finais["status_entrega"] = "Entregue"
            dados_finais["custo_frete"] = float(dados_finais["Custo_Frete"])
            dados_finais["quilometragem"] = dados_finais["Quilometragem"]
            
        elif dados_finais["Status_Entrega"] == "Pendente":
            dados_finais["status_entrega"] = "Pendente"
            dados_finais["custo_frete"] = 0.0
            dados_finais["quilometragem"] = 0.0
    else:
        dados_finais["status_entrega"] = "Perdido"
        dados_finais["custo_frete"] = 0.0
        dados_finais["quilometragem"] = 0.0

    dici_entregas[id_pedido] = dados_finais



somatorio = 0
for id in dici_entregas.values():
    if id.get("Status_Entrega") == "Entregue":   
        valor_frete = id.get("Custo_Frete")
        somatorio += valor_frete

print(somatorio)


