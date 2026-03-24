# "w" write - escrita

with open("teste4.txt", "w", encoding="utf-8") as arq:   #"W" para escrita (write)
    arq.write("\nola mundo\n")

#"A" para adicionar (append)
with open("teste4.txt", "a", encoding="utf-8") as arq:   #"A" para adicionar (append)
    arq.write("outro texto\n")

#"r" para leitura (read)

    with open("teste6.txt", "r", encoding="utf-8") as arq:
        conteudo = arq.read()
        print(conteudo)




# leitura de arquivo
try:
    with open("teste6.txt", "r", encoding="utf-8") as arq:
        conteudo = arq.read()
        print(conteudo)
except FileNotFoundError:
    print("O arquivo não foi encontrado.")
    with open("teste6.txt", "a", encoding="utf-8") as arq:
        arq.write("Ola mundo teste 6\n")
