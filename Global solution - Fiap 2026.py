#integrantes:
### Diego Gaspar - Rm568924
### Nicolas Fois Lima - Rm571619  - ***REPRESENTANTE***
### Vitor Matias do Nascimento - Rm572761

tipos_eventos = []
paises = []
regioes = []
cidades = []
areas_afetadas = []
intensidades = []
ocorrencias = []


#Perguntando a quantidade de eventos:

quantidade = int(input("Insira a quantidade de eventos: "))
while quantidade <= 0 :
    print("A quantidade de eventos não pode ser menor ou igual a 0. ")
    quantidade = int(input("tenta de novo: "))

#Coleta de dados

for i in range (0,quantidade):
    print(f"\n--- Evento {i + 1} ---")

    tipo =  input('Tipo de evento: ')
    pais = input('País: ')
    regiao = input('Região: ')
    cidade = input('Cidade: ')

    #Área com validação
    area = float(input("Área afetada (km²): "))
    while area <= 0:
        print("Área deve ser maior que zero.")
        area = float(input("Área afetada (km²): "))

    #Intensidade com validação
    intensidade = int(input("Intensidade (1 a 10): "))
    while intensidade < 1 or intensidade > 10:
        print("Intensidade deve estar entre 1 e 10.")
        intensidade = int(input("Intensidade (1 a 10): "))

    # Ocorrências
    ocorrencia = int(input("Número de ocorrências: "))

    # --- Adicionando nas listas ---
    tipos_eventos.append(tipo)
    paises.append(pais)
    regioes.append(regiao)
    cidades.append(cidade)
    areas_afetadas.append(area)
    intensidades.append(intensidade)
    ocorrencias.append(ocorrencia)

# Ánalise dos dados

total = len(tipos_eventos)
area_total = sum(areas_afetadas)
media_intensidade = sum(intensidades) / total

#evento com maior área afetada
maior_area = max(areas_afetadas)
indice_maior_area = areas_afetadas.index(maior_area)

#região com maior número de ocorrencias
maior_ocorrencia = max(ocorrencias)
indice_maior_ocorrencia = ocorrencias.index(maior_ocorrencia)

#Densidade_media (ocorrencias dividido pela área)
densidade_media = sum(ocorrencias) / area_total

#Quantidade de eventos acima da média de intensidade

eventos_acima_media = 0
for i in range(total):
    if intensidades[i] > media_intensidade:
        eventos_acima_media += 1


#Evento mais critico (maior intensidade x maior área)
#quanto maior o resultado, mais grave e extenso é o evento
criticidade = []
for i in range(total):
    criticidade.append(intensidades[i] * areas_afetadas[i])

indice_critico = criticidade.index(max(criticidade))


# --- Relatório Final ---
print("\n╔══════════════════════════════════════════════╗")
print("║     🛰️  RELATÓRIO DE MONITORAMENTO ESPACIAL   ║")
print("║         SISTEMA DE DADOS POR SATÉLITE         ║")
print("╚══════════════════════════════════════════════╝")

print("\n📊 RESUMO GERAL")
print("─" * 48)
print(f"✅ Total de eventos registrados : {total}")
print(f"🌍 Área total afetada           : {area_total} km²")
print(f"⚠️  Média de intensidade         : {media_intensidade:.1f}")

print("\n🔍 ANÁLISES")
print("─" * 48)
print(f"📍 Região com mais ocorrências  : {regioes[indice_maior_ocorrencia]}")
print(f"📈 Eventos acima da média       : {eventos_acima_media}")
print(f"💧 Densidade média              : {densidade_media:.2f} ocorrências/km²")

print("\n🚨 EVENTO MAIS CRÍTICO")
print("─" * 48)
print(f"🔥 Tipo       : {tipos_eventos[indice_critico]}")
print(f"📌 Local      : {cidades[indice_critico]}, {regioes[indice_critico]}, {paises[indice_critico]}")
print(f"💥 Intensidade: {intensidades[indice_critico]}")
print(f"🗺️  Área        : {areas_afetadas[indice_critico]} km²")

print("\n╔══════════════════════════════════════════════╗")
print(f"║     Total de desastres registrados: {total}        ║")
print("╚══════════════════════════════════════════════╝")