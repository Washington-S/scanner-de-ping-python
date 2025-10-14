import subprocess
import sys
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

hosts_list = read_hosts()   # chamando funcao

for host in hosts_list:
    if ' - ' in host:
        addr, label = host.split(' - ', 1)
    elif '-' in host:
        addr, label = host.split('-', 1)
    else:
        addr, label = host, ''  
    addr = addr.strip()
    label = label.strip()

    print(f"Verificando {addr}" + (f" - {label}" if label else "") + "...")
    
print(sys.platform) 

