import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image
import edge_tts
import asyncio
import threading
import os
import subprocess  # Adicionado para abrir a pasta
from datetime import datetime

class ExportadorVozesNeto:
    def __init__(self):
        # Configuração Global de Tema
        ctk.set_appearance_mode("light") 
        
        self.root = ctk.CTk()
        self.root.title("TEXTO-FALADO - by Paulo Neto")
        self.root.configure(fg_color="#f5f5f5")
        
        # Ícone
        caminho_icone = os.path.join("img", "icone.ico") 
        if os.path.exists(caminho_icone):
            self.root.iconbitmap(caminho_icone)
        
        # Dimensões da janela (Aumentada para 800 de altura para caber tudo com folga)
        largura, altura = 500, 650
        #self.root.resizable(False, False)
        
        # Centralizar janela na tela
        x = (self.root.winfo_screenwidth() // 2) - (largura // 2)
        y = (self.root.winfo_screenheight() // 2) - (altura // 2)
        self.root.geometry(f"{largura}x{altura}+{x}+{y}")
        
        self.texto_conteudo = ""
        self.gerando = False

        # Pasta de saída
        self.pasta_destino = "audios_gerados"
        if not os.path.exists(self.pasta_destino):
            os.makedirs(self.pasta_destino)

        # --- Carregamento do Logo ---
        caminho_logo = os.path.join("img", "logo.png")
        if os.path.exists(caminho_logo):
            try:
                img_bruta = Image.open(caminho_logo)
                self.logo_img = ctk.CTkImage(light_image=img_bruta,
                                            dark_image=img_bruta,
                                            size=(300, 150)) 
                self.label_logo = ctk.CTkLabel(self.root, image=self.logo_img, text="")
                self.label_logo.pack(pady=(20, 0))
            except Exception as e:
                print(f"Erro ao carregar imagem: {e}")

        # --- Interface Visual ---
        self.label_titulo = ctk.CTkLabel(self.root, text="Conversor TXT para MP3", 
                                         font=("Roboto", 30, "bold"), text_color="#b8114f")
        self.label_titulo.pack(pady=20)

        # BOTÃO SELECIONAR
        self.btn_abrir = ctk.CTkButton(
            self.root, 
            text="Selecionar Arquivo.txt", 
            command=self.selecionar_arquivo, 
            fg_color="#e31561",
            hover_color="#b8114f", 
            text_color="#f5dca8",
            font=("Roboto", 18, "bold"), 
            width=350, # Aumentado conforme solicitado antes
            height=50   
        )
        self.btn_abrir.pack(pady=10)

        self.label_voz = ctk.CTkLabel(self.root, text="Escolha a Voz:", 
                                      font=("Roboto", 16, "bold"), text_color="#b8114f")
        self.label_voz.pack(pady=(20, 0))
        
        # Dicionário de Vozes
        self.opcoes_vozes = {
            "Francisca (Feminina)": "pt-BR-FranciscaNeural",
            "Antonio (Masculino)": "pt-BR-AntonioNeural",
            "Thalita (Feminina)": "pt-BR-ThalitaNeural"
        }
        
        # DROPDOWN
        self.menu_vozes = ctk.CTkOptionMenu(
            self.root, 
            values=list(self.opcoes_vozes.keys()),
            fg_color="#e31561",
            button_color="#e31561",
            button_hover_color="#b8114f",
            text_color="#f5dca8",
            dropdown_fg_color="#e31561",
            dropdown_hover_color="#b8114f",
            dropdown_text_color="#f5dca8",
            font=("Roboto", 18, "bold"), 
            width=350, 
            height=50   
        )
        self.menu_vozes.pack(pady=10)
        self.menu_vozes.set("Francisca (Feminina)")

        self.label_status = ctk.CTkLabel(self.root, text="Aguardando arquivo...", font=("Roboto", 16, "bold"), text_color="#b8114f")
        self.label_status.pack(pady=(20, 0))

        # BOTÃO GERAR
        self.btn_acao = ctk.CTkButton(
            self.root, 
            text="Gerar .mp3", 
            command=self.toggle_geracao, 
            state="disabled", 
            fg_color="#f5dca8",
            hover_color="#eee0c5",
            text_color="#b8114f",
            font=("Roboto", 26, "bold"),
            width=350,
            height=100
        )
        self.btn_acao.pack(pady=20)

    def selecionar_arquivo(self):
        caminho = filedialog.askopenfilename(filetypes=[("Arquivos de Texto", "*.txt")])
        if caminho:
            try:
                with open(caminho, 'r', encoding='utf-8') as f:
                    self.texto_conteudo = f.read()
                self.label_status.configure(text=f"Pronto: {os.path.basename(caminho)}", text_color="#b8114f")
                self.btn_acao.configure(state="normal")
            except Exception:
                self.label_status.configure(text="Erro ao carregar arquivo.", text_color="red")

    async def exportar_audio(self):
        nome_amigavel = self.menu_vozes.get()
        voz_id = self.opcoes_vozes[nome_amigavel]
        
        # --- LÓGICA DE NOMEAÇÃO SEQUENCIAL ---
        arquivos = [f for f in os.listdir(self.pasta_destino) if f.endswith(".mp3")]
        numeros = []
        for f in arquivos:
            try:
                numeros.append(int(f[:2]))
            except ValueError: continue
        
        proximo_numero = max(numeros) + 1 if numeros else 1
        agora = datetime.now()
        nome_arquivo = f"{proximo_numero:02d} - Audio-data({agora.strftime('%d-%m-%Y')})_hora({agora.strftime('%H-%M')}).mp3"
        caminho_final = os.path.abspath(os.path.join(self.pasta_destino, nome_arquivo))

        try:
            # Criamos o objeto de comunicação
            communicate = edge_tts.Communicate(self.texto_conteudo, voz_id)
            
            # Criamos o arquivo manualmente para ter controle sobre a gravação
            with open(caminho_final, "wb") as f:
                async for chunk in communicate.stream():
                    if not self.gerando: # VERIFICAÇÃO DE CANCELAMENTO
                        f.close()
                        if os.path.exists(caminho_final):
                            os.remove(caminho_final) # Apaga o arquivo incompleto
                        self.finalizar_ui("Cancelado pelo usuário")
                        return # Sai da função imediatamente

                    if chunk["type"] == "audio":
                        f.write(chunk["data"])

            self.finalizar_ui(f"Salvo: {nome_arquivo}")
            subprocess.run(['explorer', '/select,', caminho_final])
            messagebox.showinfo("Concluído", f"Áudio {proximo_numero:02d} gerado!")

        except Exception as e:
            if self.gerando: # Só mostra erro se não foi cancelado propositalmente
                self.finalizar_ui("Erro na geração")
                messagebox.showerror("Erro", str(e))

    def toggle_geracao(self):
        if not self.gerando:
            self.gerando = True
            self.btn_acao.configure(
                text="CANCELAR", 
                fg_color="#b8114f", 
                hover_color="#a00e44",
                text_color="#f5dca8"
            )
            self.label_status.configure(text="Sintetizando áudio...", text_color="#b8114f")
            
            # Criamos o loop de evento para a thread
            def run_async():
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                loop.run_until_complete(self.exportar_audio())

            threading.Thread(target=run_async, daemon=True).start()
        else:
            # Aqui o botão Cancelar é apertado
            self.gerando = False 
            self.label_status.configure(text="Interrompendo...", text_color="orange")
    
    def finalizar_ui(self, mensagem):
        self.gerando = False
        self.root.after(0, lambda: self.btn_acao.configure(
            text="Gerar .mp3", 
            fg_color="#f5dca8",
            text_color="#b8114f",
            hover_color="#eee0c5",
            state="normal"
        ))
        self.root.after(0, lambda: self.label_status.configure(text=mensagem, text_color="#b8114f"))

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = ExportadorVozesNeto()
    app.run()