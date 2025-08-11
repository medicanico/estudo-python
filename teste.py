# Mini projetinho de teste no Python 🎯

# Para deixar colorido no terminal
from colorama import Fore, Style, init
init(autoreset=True)

print(Fore.CYAN + "=== Bem-vindo ao Teste Python Turbo ===\n")

# Entrada de dados
nome = input(Fore.YELLOW + "Qual seu nome? ")
idade = int(input(Fore.YELLOW + "Quantos anos você tem? "))

# Processamento
if idade >= 18:
    status = Fore.GREEN + "maior de idade"
else:
    status = Fore.RED + "menor de idade"

# Saída formatada
print(f"\nFala, {Fore.MAGENTA}{nome}{Style.RESET_ALL}! Você é {status}.")

# Extra: cálculo simples
ano_nascimento = 2025 - idade
print(Fore.CYAN + f"Você nasceu (aproximadamente) em {ano_nascimento}.")

print(Fore.BLUE + "\n=== Fim do programa ===")
