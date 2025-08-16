import customtkinter as ct
import secrets
import string

# ---------- Configuração da janela ----------
ct.set_appearance_mode("System")
ct.set_default_color_theme("dark-blue")

janela = ct.CTk()
janela.title("Gerador de Senhas")
janela.resizable(False, False)
janela.geometry("350x450")

# ---------- Função para gerar senha ----------
def gerar_senha():
    caracteres = string.ascii_letters + string.digits + string.punctuation
    tamanho = int(menu_tamanho.get())
    senha = ''.join(secrets.choice(caracteres) for _ in range(tamanho))
    
    textbox_senha.delete("1.0", "end")
    textbox_senha.insert("1.0", senha)

# ---------- Função para copiar senha ----------
def copiar_senha():
    senha = textbox_senha.get("1.0", "end").strip()
    if senha:
        janela.clipboard_clear()
        janela.clipboard_append(senha)
        janela.update()  # mantém a senha na área de transferência
        label_status.configure(text="Senha copiada ✅")
    else:
        label_status.configure(text="Nenhuma senha para copiar ❌")

# ---------- Valores para escolher tamanho da senha ----------
valores = [str(i) for i in range(4, 26)]  # strings de 4 a 25

# ---------- Widgets ----------
label_instrucoes = ct.CTkLabel(janela, text="Escolha a quantidade de caracteres")
label_instrucoes.grid(row=0, column=0, columnspan=2, padx=10, pady=(20,10), sticky="nsew")

menu_tamanho = ct.CTkOptionMenu(janela, values=valores)
menu_tamanho.set("12")  # valor padrão
menu_tamanho.grid(row=1, column=0, columnspan=2, padx=10, pady=(5,15), sticky="nsew")

botao_gerar = ct.CTkButton(janela, text="Gerar Senha", command=gerar_senha)
botao_gerar.grid(row=2, column=0, columnspan=2, padx=10, pady=(5,15), sticky="nsew")

label_resultado = ct.CTkLabel(janela, text="Senha Gerada")
label_resultado.grid(row=3, column=0, columnspan=2, padx=10, pady=(10,5), sticky="nsew")

textbox_senha = ct.CTkTextbox(janela, width=300, height=100)
textbox_senha.grid(row=4, column=0, columnspan=2, padx=10, pady=(5,10), sticky="nsew")

botao_copiar = ct.CTkButton(janela, text="Copiar Senha", command=copiar_senha)
botao_copiar.grid(row=5, column=0, columnspan=2, padx=10, pady=(5,10), sticky="nsew")

label_status = ct.CTkLabel(janela, text="")
label_status.grid(row=6, column=0, columnspan=2, padx=10, pady=(5,20), sticky="nsew")

# ---------- Rodar a janela ----------
janela.mainloop()

