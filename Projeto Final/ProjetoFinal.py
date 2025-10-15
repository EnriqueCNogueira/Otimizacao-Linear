# Importa a biblioteca PuLP para modelar e resolver o problema de programação linear:contentReference[oaicite:8]{index=8}

import pulp



# Cria o problema de otimização e indica que é de maximização da renda líquida total:contentReference[oaicite:9]{index=9}:contentReference[oaicite:10]{index=10}

prob = pulp.LpProblem("ProducaoFlorestal", pulp.LpMaximize)



# Define as variáveis de decisão E1..E5 (áreas em hectares) com limite inferior 0 e 

# limite superior conforme a área máxima de cada estrato:contentReference[oaicite:11]{index=11}:contentReference[oaicite:12]{index=12}.

E1 = pulp.LpVariable("E1", lowBound=0, upBound=21.66)

E2 = pulp.LpVariable("E2", lowBound=0, upBound=14.17)

E3 = pulp.LpVariable("E3", lowBound=0, upBound=11.33)

E4 = pulp.LpVariable("E4", lowBound=0, upBound=6.34)

E5 = pulp.LpVariable("E5", lowBound=0, upBound=7.53)



# Coeficientes conhecidos (listas definem renda líquida, rendimento de lenha, estacas e mão-de-obra por ha)

renda =    [486.5, 301.2, 195.4, 110.7, 131.2]   # Renda líquida (US$/ha) para E1..E5

lenha =    [49.63, 51.50, 39.70, 36.70, 34.90]    # Rendimento de lenha (m³/ha) para E1..E5

estacas =  [275,   170,   105,   68,    71   ]    # Rendimento de estacas/mourões (unidades/ha) para E1..E5

trabalho = [67.5,  68.3,  58.0,  56.5,  48.6  ]    # Mão-de-obra (diárias/ha) para E1..E5



# Define a função objetivo: maximizar a soma da renda líquida por ha vezes cada variável Ei:contentReference[oaicite:13]{index=13}.

# Usa-se o operador '+=' do PuLP para acrescentar o termo ao problema.

prob += (renda[0]*E1 + renda[1]*E2 + renda[2]*E3 + renda[3]*E4 + renda[4]*E5), "RendaLiquidaTotal"



# Restrições:

# 1) Produção mínima de lenha: soma(rendimento_lenha * Ei) >= 1700

prob += (lenha[0]*E1 + lenha[1]*E2 + lenha[2]*E3 + lenha[3]*E4 + lenha[4]*E5 >= 1700), "MinLenha"

# 2) Produção mínima de estacas: soma(rendimento_estacas * Ei) >= 9250

prob += (estacas[0]*E1 + estacas[1]*E2 + estacas[2]*E3 + estacas[3]*E4 + estacas[4]*E5 >= 9250), "MinEstacas"

# 3) Limite máximo de mão de obra: soma(trabalho * Ei) <= 3500

prob += (trabalho[0]*E1 + trabalho[1]*E2 + trabalho[2]*E3 + trabalho[3]*E4 + trabalho[4]*E5 <= 3500), "MaxTrabalho"



# Resolve o problema usando o solver padrão (CBC). O status da solução fica armazenado em prob.status:contentReference[oaicite:14]{index=14}.

status = prob.solve()



# Imprime o status da solução. Em PuLP, LpStatus[prob.status] retorna 'Optimal' se ótimo:contentReference[oaicite:15]{index=15}.

# Convertendo para português: 'Optimal' -> 'Ótimo'.

status_str = pulp.LpStatus[status]

print("Status da solução:", "Ótimo" if status_str == 'Optimal' else status_str)



# Calcula e exibe o valor da função objetivo (renda líquida máxima), formatando com duas casas decimais.

valor_obj = pulp.value(prob.objective)

print(f"Renda Líquida Máxima (US$) = {valor_obj:.2f}")



# Exibe os valores ótimos encontrados para as variáveis E1 a E5 (área em hectares).

print(f"E1 = {pulp.value(E1):.2f} ha")

print(f"E2 = {pulp.value(E2):.2f} ha")

print(f"E3 = {pulp.value(E3):.2f} ha")

print(f"E4 = {pulp.value(E4):.2f} ha")

print(f"E5 = {pulp.value(E5):.2f} ha")



# Compara o valor obtido da função objetivo com o valor esperado (US$ 18.099,58) informado no enunciado.

esperado = 18099.58

if abs(valor_obj - esperado) < 1e-2:

    print("O valor obtido coincide com o valor esperado (18.099,58) — está correto.")

else:

    print("O valor obtido **não** coincide com o valor esperado.")