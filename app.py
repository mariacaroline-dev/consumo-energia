# Calculadora de Consumo Elétrico Inteligente

print("="*30)
print(" CALCULADORA DE ENERGIA ")
print("="*30)

# Entrada de dados
aparelho = input("Nome do aparelho (ex: Geladeira): ")
potencia = float(input(f"Potência de {aparelho} em Watts (W): "))
horas_dia = float(input(f"Quantas horas por dia o(a) {aparelho} fica ligado(a)? "))

# Cálculo do consumo mensal (30 dias)
# Fórmula: (Watts * horas * dias) / 1000
consumo_mensal = (potencia * horas_dia * 30) / 1000

# Cálculo de custo estimado (Baseado em R$ 0,75 por kWh)
custo_estimado = consumo_mensal * 0.75

# Exibição do resultado
print("-" * 30)
print(f"🔹 Aparelho: {aparelho}")
print(f"⚡ Consumo estimado: {consumo_mensal:.2f} kWh/mês")
print(f"💰 Custo estimado: R$ {custo_estimado:.2f} (Base: R$ 0,75/kWh)")
print("-" * 30)