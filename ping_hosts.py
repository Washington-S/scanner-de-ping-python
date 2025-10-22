import subprocess
import sys
import datetime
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

results = []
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
        cmd = ['ping', '-c', '1', '-W', '1', addr]      # comando usado no (linux/mac)

    
    try:
            # executa o comando ping e captura a saida(sem mostrar no terminal) e converte para texto
        resultado = subprocess.run(cmd, capture_output=True, text=True, timeout=3)
            # pega a saída (stdout ou stderr) e coloca em minusculas
        saida = (resultado.stdout or resultado.stderr or '').lower()

        if 'tempo=' in saida or 'time=' in saida:
            status = 'Ativo'
            print(f'{addr} está {status} ✅\n')  # se houver, o host respondeu
        else:
            status = 'Inativo'
            print(f'{addr} está {status} ❌\n') # se não houver, o host NÃO respondeu

    except subprocess.TimeoutExpired:
        print(f'{addr} inativo (timeout) ❌')   # se o comando demorar demais
    except Exception as e:
        print(f'{addr} erro ao executar ping: {e}') # se ocorrer outro erro
    # guarda cada resultado em results=[]
    results.append({'addr': addr, 'label': label, 'status': status})

now = datetime.datetime.now().strftime('%y-%m-%d %H:%M:%S')  # data atual

output_file = 'resultado.txt'
with open(output_file, 'w', encoding='utf-8') as f:
    # ---------- Cabeçalho -----------
    f.write(f"{'Relatório de Pings':^70}\n")     
    f.write(f"{'Gerado em: ' + now:^70}\n\n")
    f.write("-"*70 + "\n")    # linha para separar
    # ---------- Cabeçalho da tabela -----------
    f.write(f'{"Endereço":<25} {"Descrição":<30} {"Status":<15}\n')
    f.write("-"*70 + '\n')
    
    # Separa os hosts entre ativos e inativos
    ativos = [r for r in results if r['status'].startswith('Ativo')] 
    inativos = [r for r in results if not r['status'].startswith('Ativo')]
    '''ativos = []
    for r in results:
        if r['status'].startswith('Ativo'):
            ativos.append(r)'''
    # ---------- Hosts Ativos -----------
    for r in ativos:
        linha = f"{r['addr']:<25}" + (f"{r['label']:<30}" if r['label'] else '') + f" {r['status']:<15}\n"
        f.write(linha)
    # ---------- Hosts Inativos ---------
    for r in inativos:
        linha = f"- {r['addr']}" + (f" - {r['label']}" if r['label'] else '') + f" ({r['status']})\n"
        f.write(linha)
           
    # ---------- Rodapé do Relatório -----------
    f.write("\n" + "-"*70 + "\n")
    f.write(f"Resumo: {len(ativos)} ativos / {len(inativos)} inativos (Total: {len(results)})\n")   # Resumo com a contagem total de hosts A/I

print(f'\nRelatório salvo em "{output_file}" — {len(ativos)} ativos de {len(results)} testados. ')
