import customtkinter as ctk
import wmi

# Configuração visual do tema
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class OSInfoApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Configurações da Janela
        self.title("Informações do Sistema Operacional")
        self.geometry("520x420")
        self.resizable(False, False)

        # Cabeçalho
        self.header_frame = ctk.CTkFrame(self, fg_color="#1f2937", corner_radius=10)
        self.header_frame.pack(pady=15, padx=20, fill="x")

        self.title_label = ctk.CTkLabel(
            self.header_frame,
            text="🪟 Detalhes do Windows (WMI)",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#60a5fa",
        )
        self.title_label.pack(pady=10)

        # Container para os Cards de Informações
        self.info_container = ctk.CTkFrame(self, fg_color="transparent")
        self.info_container.pack(pady=5, padx=20, fill="x")

        # Coleta os dados usando o WMI (código original)
        c = wmi.WMI()
        os_data = c.Win32_OperatingSystem()[0]

        # Limpa o nome do SO para remover detalhes extras do registro como "|C:\WINDOWS..."
        raw_name = os_data.Name.split("|")[0] if os_data.Name else "Desconhecido"

        # Adicionando os Cards Coloridos na Interface
        self.add_info_card(
            "Nome do SO", raw_name, "💻", "#3b82f6"
        )  # Azul
        self.add_info_card(
            "Versão / Build", os_data.Version, "📌", "#a855f7"
        )  # Roxo
        self.add_info_card(
            "Fabricante", os_data.Manufacturer, "🏢", "#22c55e"
        )  # Verde
        self.add_info_card(
            "Arquitetura", os_data.OSArchitecture, "⚡", "#f97316"
        )  # Laranja

    def add_info_card(self, title, value, icon, accent_color):
        # Card individual compacto
        card = ctk.CTkFrame(self.info_container, corner_radius=8, height=50)
        card.pack(pady=5, fill="x")
        card.pack_propagate(False)

        # Barra lateral colorida de destaque
        accent_bar = ctk.CTkFrame(
            card, width=6, fg_color=accent_color, corner_radius=0
        )
        accent_bar.pack(side="left", fill="y")

        # Texto do Ícone + Título
        label_title = ctk.CTkLabel(
            card,
            text=f"{icon}  {title}:",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#9ca3af",
        )
        label_title.pack(side="left", padx=12)

        # Valor da Informação
        label_value = ctk.CTkLabel(
            card,
            text=value,
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#ffffff",
        )
        label_value.pack(side="right", padx=12)


if __name__ == "__main__":
    app = OSInfoApp()
    app.mainloop()