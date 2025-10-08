'''
 
'r'  -> Usado somente para ler algo
'w'  -> Usado somente para escrever algo
'r+' -> Usado para ler e escrever algo
'a'  -> Usado para acrescentar algo

'''

def read_hosts():
    hosts = []    # lista vazia
    with open('hosts.txt','r', encoding='utf-8') as file:  # abre o arquivo e usa encoding para não dar erros de caracteres
        for line in file:
            line = line.strip()   # remove espacos e quebras de linha 
            if not line or line.startswith('#'): # pula linhas vazias ou comentarios
                continue
            hosts.append(line)     # adiciona a linha na lista
    return hosts

lista = read_hosts()   # chamando funcao

for host in lista:
    print(host, '\n')