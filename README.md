# Analisador de Logs

Ferramenta em Python que analisa um ficheiro auth.log e deteta tentativas de brute-force por SSH.

## O que faz
- Lê um log de autenticação indicado pelo utilizador
- Conta logins falhados e com sucesso
- Mostra o top de IPs atacantes e os utilizadores mais visados
- Deteta brute-force: IPs acima de um limite escolhido pelo utilizador
- Gera um relatorio em relatorio.txt
- Mostra os ataques por hora do dia
- Gerar bloquear.txt com os IPs acima do limite

## Como correr
    python3 analisador.py

O programa pergunta o caminho do log e o limite de tentativas.
Podes testar com o ficheiro de exemplo exemplo_auth.log.txt.

## Exemplo de output
Ver exemplo_relatorio.txt.

## Nota
Usar apenas em logs de sistemas teus ou com autorizacao.
