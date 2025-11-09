from tkinter import * # Importa a biblioteca de interface
from datetime import datetime # Importa data e hora
from tkcalendar import Calendar # Importa o calendário
import locale # Importa idioma local

def dia_semana(date): # Função para pegar o dia da semana
    dias_semana = ["Segunda-feira", "Terça-feira", "Quarta-feira",
                   "Quinta-feira", "Sexta-feira", "Sábado", "Domingo"] # Lista dos dias
    return dias_semana[date.weekday()] # Retorna o nome do dia atual

def data_hora(): # Função que mostra hora e data
    locale.setlocale(locale.LC_TIME, 'pt_BR.utf8') # Define idioma português
    data_atual = datetime.now() # Pega data e hora atuais
    hora_atual = data_atual.strftime("%H:%M:%S") # Formata a hora
    data_hora_atual = dia_semana(data_atual) + ", " + data_atual.strftime("%d de %B") # Monta texto com dia e mês
    clock.config(text=hora_atual + '\n' + data_hora_atual) # Mostra hora e data na tela
    clock.after(1000, data_hora) # Atualiza a cada segundo

root = Tk() # Cria a janela principal
root.geometry("450x400") # Define o tamanho da janela

clock = Label(root, font=("Times", 20, "bold")) # Cria o texto da hora e data
clock.pack(fill="both", expand=True) # Mostra o texto na janela

cal = Calendar(root,  # Cria o calendário
               font="Arial 14",
               selectmode='day', # Modo de seleção por dia
               locale='pt_BR', # Idioma português
               year=datetime.now().year, # Ano atual
               month=datetime.now().month, # Mês atual
               day=datetime.now().day) # Dia atual
cal.pack(fill="both", expand=True) # Mostra o calendário na janela

data_hora() # Chama a função de hora e data
root.title("Calendário") # Define o título da janela
# Banco de dados relacional (SQLite) ---
import sqlite3

# Cria o banco e a tabela (só na primeira vez)
def criar_tabela():
    conn = sqlite3.connect('calendario.db')
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS eventos (data TEXT, evento TEXT)')
    conn.commit()
    conn.close()

# Função para salvar evento no banco
def salvar_evento():
    data = cal.get_date()
    evento = entrada_evento.get()
    if evento.strip() == "":
        resultado.config(text="Digite um evento antes de salvar.", fg="red")
        return
    conn = sqlite3.connect('calendario.db')
    c = conn.cursor()
    c.execute('INSERT INTO eventos VALUES (?, ?)', (data, evento))
    conn.commit()
    conn.close()
    resultado.config(text=f"Evento salvo para {data}!", fg="green")
    entrada_evento.delete(0, END)

# Função para mostrar eventos da data escolhida
def mostrar_eventos():
    data = cal.get_date()
    conn = sqlite3.connect('calendario.db')
    c = conn.cursor()
    c.execute('SELECT evento FROM eventos WHERE data=?', (data,))
    eventos = c.fetchall()
    conn.close()
    if eventos:
        lista = "\n".join([e[0] for e in eventos])
        resultado.config(text=f"Eventos em {data}:\n{lista}", fg="black")
    else:
        resultado.config(text=f"Sem eventos em {data}.", fg="gray")

# Campos e botões para interação
Label(root, text="Descrição do evento:").pack()
entrada_evento = Entry(root, width=40)
entrada_evento.pack(pady=5)

Button(root, text="Salvar evento", command=salvar_evento).pack(pady=3)
Button(root, text="Mostrar eventos", command=mostrar_eventos).pack(pady=3)

resultado = Label(root, text="", justify=LEFT)
resultado.pack(pady=10)

# Cria o banco ao iniciar o programa
criar_tabela()

root.mainloop() # Mantém a janela aberta
