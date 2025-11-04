# --- Desafio Integrador: Soluções Inteligentes do Cotidiano ---
#
# Um script Python com um menu interativo para:
# 1. Calcular o consumo de energia elétrica.
# 2. Converter temperaturas.
# 3. Gerenciar uma agenda de filmes (com JSON e API opcional).
#
# Autor Alexandre Alan

import json
import os
import time
try:
    import requests
except ImportError:
    print("Biblioteca 'requests' não instalada.")
    print("A funcionalidade de busca de filmes por API (opcional) não funcionará.")
    print("Para instalar, use: pip install requests")
    requests = None

# --- Constantes Globais ---
TARIFA_KWH = 0.85  # Valor fixo para o kWh (ex: R$ 0,85)
NOME_ARQUIVO_JSON = "agenda_filmes.json"
OMDB_API_KEY = "SUA_CHAVE_AQUI"  # IMPORTANTE: Substitua pela sua chave gratuita da OMDb API

# --- Funções Utilitárias ---

def limpar_tela():
    """Limpa o terminal para uma melhor visualização."""
    os.system('cls' if os.name == 'nt' else 'clear')

def pausa(segundos=2):
    """Pausa a execução por um tempo determinado."""
    time.sleep(segundos)

def input_float(mensagem):
    """Solicita um float ao usuário, tratando exceções."""
    while True:
        try:
            valor = float(input(mensagem))
            return valor
        except ValueError:
            print("Erro: Por favor, digite um número válido.")

# --- Funcionalidade 1: Cálculo de Consumo de Energia ---

def calcular_consumo_energia():
    """
    Solicita dados do usuário e calcula o consumo mensal de energia
    e o custo estimado.
    """
    limpar_tela()
    print("--- 1. Cálculo de Consumo de Energia ---")
    
    try:
        potencia_watts = input_float("Informe a potência do equipamento (em Watts): ")
        tempo_horas = input_float("Informe o tempo de uso diário (em horas): ")
        dias_mes = int(input_float("Informe o número de dias no mês: "))

        if potencia_watts < 0 or tempo_horas < 0 or dias_mes < 0:
            print("\nErro: Todos os valores devem ser positivos.")
            return

        # Cálculo
        consumo_diario_kwh = (potencia_watts * tempo_horas) / 1000
        consumo_mensal_kwh = consumo_diario_kwh * dias_mes
        custo_mensal = consumo_mensal_kwh * TARIFA_KWH

        # Exibição
        print("\n--- Resultado ---")
        print(f"Consumo Mensal: {consumo_mensal_kwh:.2f} kWh")
        print(f"Custo Mensal Estimado: R$ {custo_mensal:.2f}")

        # Estrutura de decisão (dicas)
        if consumo_mensal_kwh > 50:
            print("\n(!) Dica: Este aparelho representa um consumo considerável.")
            print("     Considere usá-lo com moderação ou verificar seu selo Procel.")
        elif consumo_mensal_kwh > 20:
            print("\n(!) Dica: Consumo moderado. Lembre-se de desligar quando não estiver em uso.")

    except ValueError:
        print("Erro: Entrada inválida. Por favor, insira apenas números.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")


# --- Funcionalidade 2: Conversor de Temperatura ---

# Funções de conversão (modularização)
def celsius_para_fahrenheit(celsius):
    """Converte Celsius para Fahrenheit."""
    return (celsius * 9/5) + 32

def fahrenheit_para_celsius(fahrenheit):
    """Converte Fahrenheit para Celsius."""
    return (fahrenheit - 32) * 5/9

def celsius_para_kelvin(celsius):
    """Converte Celsius para Kelvin."""
    return celsius + 273.15

def kelvin_para_celsius(kelvin):
    """Converte Kelvin para Celsius."""
    return kelvin - 273.15

def iniciar_conversor_temperatura():
    """Menu principal para o conversor de temperaturas."""
    limpar_tela()
    print("--- 2. Conversor de Temperatura ---")
    print("Escolha o tipo de conversão:")
    print("  1. Celsius -> Fahrenheit")
    print("  2. Fahrenheit -> Celsius")
    print("  3. Celsius -> Kelvin")
    print("  4. Kelvin -> Celsius")
    print("  0. Voltar")

    escolha = input("Opção: ")

    try:
        if escolha == '1':
            temp_c = input_float("Digite a temperatura em Celsius: ")
            temp_f = celsius_para_fahrenheit(temp_c)
            print(f"Resultado: {temp_c}°C equivalem a {temp_f:.2f}°F")
            
        elif escolha == '2':
            temp_f = input_float("Digite a temperatura em Fahrenheit: ")
            temp_c = fahrenheit_para_celsius(temp_f)
            print(f"Resultado: {temp_f}°F equivalem a {temp_c:.2f}°C")

        elif escolha == '3':
            temp_c = input_float("Digite a temperatura em Celsius: ")
            temp_k = celsius_para_kelvin(temp_c)
            print(f"Resultado: {temp_c}°C equivalem a {temp_k:.2f} K")

        elif escolha == '4':
            temp_k = input_float("Digite a temperatura em Kelvin: ")
            if temp_k < 0:
                print("Erro: A temperatura em Kelvin não pode ser negativa (zero absoluto é 0 K).")
                return
            temp_c = kelvin_para_celsius(temp_k)
            print(f"Resultado: {temp_k} K equivalem a {temp_c:.2f}°C")
        
        elif escolha == '0':
            return
        
        else:
            print("Opção inválida.")

    except ValueError:
        print("Erro: Valor de temperatura inválido.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")


# --- Funcionalidade 3: Agenda de Filmes (JSON & API) ---

def carregar_filmes():
    """Carrega a lista de filmes do arquivo JSON."""
    try:
        with open(NOME_ARQUIVO_JSON, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []  # Retorna lista vazia se o arquivo não existir
    except json.JSONDecodeError:
        print(f"Erro ao ler o arquivo {NOME_ARQUIVO_JSON}. Pode estar corrompido.")
        return []
    except Exception as e:
        print(f"Erro ao carregar filmes: {e}")
        return []

def salvar_filmes(filmes):
    """Salva a lista de filmes no arquivo JSON."""
    try:
        with open(NOME_ARQUIVO_JSON, 'w', encoding='utf-8') as f:
            json.dump(filmes, f, indent=4, ensure_ascii=False)
        print("\nFilmes salvos com sucesso!")
    except IOError as e:
        print(f"Erro ao salvar o arquivo: {e}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado ao salvar: {e}")

def adicionar_filme_manual(filmes):
    """Adiciona um filme manualmente à lista."""
    print("\nAdicionar Filme Manualmente:")
    nome = input("  Nome do filme: ")
    genero = input("  Gênero: ")
    ano = input("  Ano de lançamento: ")
    
    if not nome:
        print("O nome do filme é obrigatório.")
        return

    filme = {
        "nome": nome,
        "genero": genero,
        "ano": ano
    }
    filmes.append(filme)
    print(f"Filme '{nome}' adicionado.")

def adicionar_filme_api(filmes):
    """(Opcional) Busca detalhes de um filme na OMDb API e o adiciona."""
    global requests # Garante que estamos usando o módulo importado
    
    print("\nBuscar Filme na OMDb API:")
    
    # Validação do Requests e da Chave API
    if requests is None:
        print("A biblioteca 'requests' é necessária para esta função.")
        print("A instalação pode ter falhado no início.")
        return
        
    if OMDB_API_KEY == "SUA_CHAVE_AQUI":
        print("Erro: Chave da OMDb API não configurada.")
        print("Por favor, edite a constante OMDB_API_KEY no topo do script.")
        print("Você pode obter uma chave gratuita em: http://www.omdbapi.com/apikey.aspx")
        return

    nome_busca = input("  Digite o nome do filme para buscar: ")
    if not nome_busca:
        return

    url = f"http://www.omdbapi.com/?t={nome_busca}&apikey={OMDB_API_KEY}"
    
    try:
        response = requests.get(url)
        response.raise_for_status()  # Verifica erros HTTP
        data = response.json()

        if data.get("Response") == "True":
            filme = {
                "nome": data.get("Title", "N/A"),
                "genero": data.get("Genre", "N/A"),
                "ano": data.get("Year", "N/A"),
                "diretor": data.get("Director", "N/A"),
                "nota_imdb": data.get("imdbRating", "N/A")
            }
            print("\nFilme encontrado:")
            print(f"  Nome: {filme['nome']}")
            print(f"  Ano: {filme['ano']}")
            print(f"  Gênero: {filme['genero']}")
            print(f"  Nota IMDb: {filme['nota_imdb']}")

            confirmar = input("Deseja adicionar este filme à sua agenda? (s/n): ").lower()
            if confirmar == 's':
                filmes.append(filme)
                print(f"Filme '{filme['nome']}' adicionado.")
            else:
                print("Filme não adicionado.")
        
        else:
            print(f"Erro ao buscar filme: {data.get('Error', 'Resposta inválida da API')}")

    except requests.exceptions.RequestException as e:
        print(f"Erro de conexão com a API: {e}")
    except Exception as e:
        print(f"Ocorreu um erro inesperado na busca: {e}")

def listar_filmes(filmes):
    """Exibe todos os filmes da lista."""
    print("\n--- Meus Filmes ---")
    if not filmes:
        print("Nenhum filme na agenda.")
        return

    for i, filme in enumerate(filmes, 1):
        print(f"\n{i}. {filme.get('nome', 'Sem Título')} ({filme.get('ano', 'N/A')})")
        print(f"   Gênero: {filme.get('genero', 'N/A')}")
        # Mostra detalhes extras se vieram da API
        if 'nota_imdb' in filme:
            print(f"   Diretor: {filme.get('diretor', 'N/A')}")
            print(f"   Nota IMDb: {filme.get('nota_imdb', 'N/A')}")
    print("-" * 20)


def gerenciar_agenda_filmes():
    """Menu principal para a agenda de filmes."""
    
    # Carrega os filmes do JSON ao iniciar esta seção
    filmes = carregar_filmes()

    while True:
        limpar_tela()
        print("--- 3. Agenda de Filmes ---")
        print("  1. Adicionar filme (Manual)")
        print("  2. Buscar e Adicionar (OMDb API)")
        print("  3. Listar filmes")
        print("  0. Salvar e Voltar ao Menu Principal")
        
        escolha = input("Opção: ")
        
        if escolha == '1':
            adicionar_filme_manual(filmes)
            pausa(2)
        
        elif escolha == '2':
            adicionar_filme_api(filmes)
            input("\nPressione Enter para continuar...")
        
        elif escolha == '3':
            listar_filmes(filmes)
            input("\nPressione Enter para continuar...")
        
        elif escolha == '0':
            # Salva os dados no JSON antes de sair
            salvar_filmes(filmes)
            pausa(1.5)
            break
            
        else:
            print("Opção inválida.")
            pausa(1)


# --- Menu Principal e Execução ---

def mostrar_menu_principal():
    """Exibe o menu principal do assistente."""
    limpar_tela()
    print("===========================================")
    print("    Assistente de Soluções Inteligentes    ")
    print("===========================================")
    print("Escolha uma opção:")
    print("  1. Cálculo de Consumo de Energia")
    print("  2. Conversor de Temperatura")
    print("  3. Agenda de Filmes")
    print("\n  4. Sair")
    print("-------------------------------------------")

def main():
    """Função principal que executa o loop do menu."""
    while True:
        mostrar_menu_principal()
        escolha = input("Digite sua opção: ")

        if escolha == '1':
            calcular_consumo_energia()
            input("\nPressione Enter para voltar ao menu...")
        
        elif escolha == '2':
            iniciar_conversor_temperatura()
            input("\nPressione Enter para voltar ao menu...")
        
        elif escolha == '3':
            gerenciar_agenda_filmes()
            
        elif escolha == '4':
            print("\nObrigado por usar o assistente. Até logo!")
            break
            
        else:
            print("\nOpção inválida. Tente novamente.")
            pausa(1.5)

if __name__ == "__main__":
    main()