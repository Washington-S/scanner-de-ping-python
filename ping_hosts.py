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
    
    if sys.platform.startswith('win'):         # monta o comando 'ping' de acordo com o sistema operacional
        cmd = ['ping', '-n','1', '-w', '1000', addr]     # usado no windows
    
    else:
        cmd = ['ping', '-c', '1', '-w', '1', addr]      # comando usado no (linux/mac)

    
    try:
            # executa o comando ping e captura a saida(sem mostrar no terminal) e converte para texto
        resultado = subprocess.run(cmd, capture_output=True, text=True, timeout=3)
            # pega a saída (stdout ou stderr) e coloca em minusculas
        saida = (resultado.stdout or resultado.stderr or '').lower()

        if 'tempo=' in saida or 'time=' in saida:
            print(f'{addr} está ativo ✅')  # se houver, o host respondeu
        else:
            print(f'{addr} está inátivo ❌') # se não houver, o host NÃO respondeu

    except subprocess.TimeoutExpired:
        print(f'{addr} inativo (timeout) ❌')   # se o comando demorar demais
    except Exception as e:
        print(f'{addr} erro ao executar ping: {e}') # se ocorrer outro erro