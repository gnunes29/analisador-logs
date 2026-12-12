caminho = input("Caminho do log (ex: auth.log): ")

try:
	with open(caminho) as f:
    		linhas = f.readlines()
except FileNotFoundError:
	print("Ficheiro não encontrado:", caminho)
	exit()

falhas = 0
sucessos = 0
ips = []
utilizadores = []

for linha in linhas:
    if "Failed password" in linha:
        falhas = falhas + 1
        ip = linha.split("from ")[1].split()[0]
        ips.append(ip)
        depois = linha.split("for ")[1]
        if depois.startswith("invalid user "):
            utilizadores.append(depois.split()[2])
        else:
            utilizadores.append(depois.split()[0])
    elif "Accepted password" in linha:
        sucessos = sucessos + 1

try:
	limite = int(input("Limite de tentativas para brute-force: "))
except ValueError:
	print("O limite tem de ser um numero inteiro.")
	exit()
top = sorted(set(ips), key=ips.count, reverse=True)
top_u = sorted(set(utilizadores), key=utilizadores.count, reverse=True)

relatorio = []
relatorio.append("Relatorio de seguranca")
relatorio.append("=" * 30)
relatorio.append(f"Tentativas falhadas: {falhas}")
relatorio.append(f"Logins com sucesso: {sucessos}")

relatorio.append("\nTop IPs atacantes")
for ip in top:
    relatorio.append(f"  {ip}: {ips.count(ip)} ataques")

relatorio.append("\nUtilizadores mais visados")
for u in top_u:
    relatorio.append(f"  {u}: {utilizadores.count(u)} tentativas")

relatorio.append(f"\nPossivel brute-force (mais de {limite} tentativas)")
for ip in top:
    if ips.count(ip) > limite:
        relatorio.append(f"  {ip}: {ips.count(ip)} tentativas")

texto = "\n".join(relatorio)
print(texto)

with open("relatorio.txt", "w") as r:
    r.write(texto + "\n")

print("\nRelatorio guardado em relatorio.txt")
