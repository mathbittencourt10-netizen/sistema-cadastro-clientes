from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
    QGroupBox, QMessageBox, QHeaderView
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from controllers.cliente_controller import ClienteController
from models.cliente import Cliente


class MainWindow(QMainWindow):
    """Janela principal do sistema de cadastro de clientes."""

    def __init__(self):
        super().__init__()
        self.controller = ClienteController()
        self.cliente_selecionado_id = None
        self._configurar_janela()
        self._criar_interface()
        self.carregar_clientes()

    def _configurar_janela(self):
        self.setWindowTitle("Sistema de Cadastro de Clientes")
        self.setMinimumSize(950, 600)
        self.setStyleSheet("""
            QMainWindow        { background-color: #F0F4F8; }
            QGroupBox          { font-weight: bold; border: 1px solid #CBD5E0;
                                 border-radius: 6px; margin-top: 10px; padding-top: 10px; }
            QGroupBox::title   { subcontrol-origin: margin; left: 10px; padding: 0 5px; }
            QLineEdit          { padding: 6px 8px; border: 1px solid #CBD5E0;
                                 border-radius: 4px; font-size: 13px; background: white; }
            QLineEdit:focus    { border: 1px solid #1D9E75; }
            QPushButton        { padding: 8px 16px; border-radius: 4px;
                                 font-size: 13px; font-weight: bold; border: none; }
            QPushButton:hover  { opacity: 0.85; }
            QTableWidget       { background: white; gridline-color: #E2E8F0;
                                 font-size: 13px; }
            QHeaderView::section { background-color: #0B2545; color: white;
                                   padding: 6px; font-weight: bold; }
        """)

    def _criar_interface(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # Título
        titulo = QLabel("Sistema de Cadastro de Clientes")
        titulo.setFont(QFont("Arial", 16, QFont.Bold))
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("color: #0B2545; padding: 4px;")
        layout.addWidget(titulo)

        # Corpo: formulário (esquerda) + tabela (direita)
        corpo = QHBoxLayout()
        corpo.setSpacing(12)
        layout.addLayout(corpo)

        corpo.addWidget(self._criar_formulario(), stretch=0)
        corpo.addWidget(self._criar_painel_tabela(), stretch=1)

        # Status bar
        self.statusBar().showMessage("Pronto.")

    # ------------------------------------------------------------------ #
    #  Formulário                                                          #
    # ------------------------------------------------------------------ #

    def _criar_formulario(self) -> QGroupBox:
        grupo = QGroupBox("Dados do Cliente")
        grupo.setFixedWidth(310)
        layout = QVBoxLayout(grupo)
        layout.setSpacing(6)

        self.entry_nome     = self._campo(layout, "Nome completo *")
        self.entry_cpf      = self._campo(layout, "CPF *")
        self.entry_email    = self._campo(layout, "E-mail *")
        self.entry_telefone = self._campo(layout, "Telefone")

        layout.addSpacing(10)

        self.btn_cadastrar = QPushButton("✔  Cadastrar")
        self.btn_cadastrar.setStyleSheet("background-color: #1D9E75; color: white;")
        self.btn_cadastrar.clicked.connect(self.cadastrar_cliente)
        layout.addWidget(self.btn_cadastrar)

        self.btn_atualizar = QPushButton("✎  Salvar Alterações")
        self.btn_atualizar.setStyleSheet("background-color: #1C7293; color: white;")
        self.btn_atualizar.setEnabled(False)
        self.btn_atualizar.clicked.connect(self.atualizar_cliente)
        layout.addWidget(self.btn_atualizar)

        btn_limpar = QPushButton("✕  Limpar")
        btn_limpar.setStyleSheet("background-color: #718096; color: white;")
        btn_limpar.clicked.connect(self.limpar_campos)
        layout.addWidget(btn_limpar)

        layout.addStretch()
        return grupo

    def _campo(self, layout: QVBoxLayout, label: str) -> QLineEdit:
        layout.addWidget(QLabel(label))
        entry = QLineEdit()
        layout.addWidget(entry)
        return entry

    # ------------------------------------------------------------------ #
    #  Painel de tabela                                                    #
    # ------------------------------------------------------------------ #

    def _criar_painel_tabela(self) -> QGroupBox:
        grupo = QGroupBox("Clientes Cadastrados")
        layout = QVBoxLayout(grupo)

        # Barra de busca + botão excluir
        barra = QHBoxLayout()
        self.entry_busca = QLineEdit()
        self.entry_busca.setPlaceholderText("🔍  Buscar por nome...")
        self.entry_busca.textChanged.connect(self.buscar_cliente)

        btn_excluir = QPushButton("🗑  Excluir Selecionado")
        btn_excluir.setStyleSheet("background-color: #C0392B; color: white;")
        btn_excluir.clicked.connect(self.excluir_cliente)

        barra.addWidget(self.entry_busca)
        barra.addWidget(btn_excluir)
        layout.addLayout(barra)

        # Tabela
        self.tabela = QTableWidget()
        self.tabela.setColumnCount(5)
        self.tabela.setHorizontalHeaderLabels(["ID", "Nome", "CPF", "E-mail", "Telefone"])
        self.tabela.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabela.setSelectionBehavior(QTableWidget.SelectRows)
        self.tabela.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tabela.setAlternatingRowColors(True)
        self.tabela.setColumnHidden(0, True)
        self.tabela.clicked.connect(self.selecionar_linha)
        layout.addWidget(self.tabela)

        return grupo

    # ------------------------------------------------------------------ #
    #  Ações                                                               #
    # ------------------------------------------------------------------ #

    def carregar_clientes(self, clientes=None):
        if clientes is None:
            clientes = self.controller.listar()
        self.tabela.setRowCount(0)
        for cliente in clientes:
            row = self.tabela.rowCount()
            self.tabela.insertRow(row)
            self.tabela.setItem(row, 0, QTableWidgetItem(str(cliente.id)))
            self.tabela.setItem(row, 1, QTableWidgetItem(cliente.nome))
            self.tabela.setItem(row, 2, QTableWidgetItem(cliente.cpf))
            self.tabela.setItem(row, 3, QTableWidgetItem(cliente.email))
            self.tabela.setItem(row, 4, QTableWidgetItem(cliente.telefone or ""))

    def _dados_form(self) -> dict:
        return {
            "nome":     self.entry_nome.text().strip(),
            "cpf":      self.entry_cpf.text().strip(),
            "email":    self.entry_email.text().strip(),
            "telefone": self.entry_telefone.text().strip(),
        }

    def _validar(self, dados: dict) -> bool:
        if not dados["nome"] or not dados["cpf"] or not dados["email"]:
            QMessageBox.warning(self, "Atenção", "Nome, CPF e e-mail são obrigatórios.")
            return False
        if "@" not in dados["email"] or "." not in dados["email"]:
            QMessageBox.warning(self, "Atenção", "Informe um e-mail válido.")
            return False
        return True

    def cadastrar_cliente(self):
        dados = self._dados_form()
        if not self._validar(dados):
            return
        try:
            self.controller.cadastrar(Cliente(**dados))
            self.carregar_clientes()
            self.limpar_campos()
            self.statusBar().showMessage("✔ Cliente cadastrado com sucesso!")
        except Exception as e:
            QMessageBox.critical(self, "Erro", str(e))

    def atualizar_cliente(self):
        if self.cliente_selecionado_id is None:
            return
        dados = self._dados_form()
        if not self._validar(dados):
            return
        try:
            self.controller.atualizar(Cliente(id=self.cliente_selecionado_id, **dados))
            self.carregar_clientes()
            self.limpar_campos()
            self.statusBar().showMessage("✔ Cliente atualizado com sucesso!")
        except Exception as e:
            QMessageBox.critical(self, "Erro", str(e))

    def excluir_cliente(self):
        linha = self.tabela.currentRow()
        if linha < 0:
            QMessageBox.warning(self, "Atenção", "Selecione um cliente para excluir.")
            return
        nome = self.tabela.item(linha, 1).text()
        if QMessageBox.question(self, "Confirmar exclusão",
                                f"Deseja excluir o cliente '{nome}'?",
                                QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            try:
                self.controller.excluir(int(self.tabela.item(linha, 0).text()))
                self.carregar_clientes()
                self.limpar_campos()
                self.statusBar().showMessage("✔ Cliente excluído com sucesso!")
            except Exception as e:
                QMessageBox.critical(self, "Erro", str(e))

    def buscar_cliente(self):
        texto = self.entry_busca.text().strip()
        clientes = self.controller.buscar_por_nome(texto) if texto else self.controller.listar()
        self.carregar_clientes(clientes)

    def selecionar_linha(self):
        linha = self.tabela.currentRow()
        if linha >= 0:
            self.cliente_selecionado_id = int(self.tabela.item(linha, 0).text())
            self.entry_nome.setText(self.tabela.item(linha, 1).text())
            self.entry_cpf.setText(self.tabela.item(linha, 2).text())
            self.entry_email.setText(self.tabela.item(linha, 3).text())
            self.entry_telefone.setText(self.tabela.item(linha, 4).text())
            self.btn_cadastrar.setEnabled(False)
            self.btn_atualizar.setEnabled(True)

    def limpar_campos(self):
        for entry in (self.entry_nome, self.entry_cpf, self.entry_email,
                      self.entry_telefone, self.entry_busca):
            entry.clear()
        self.cliente_selecionado_id = None
        self.btn_cadastrar.setEnabled(True)
        self.btn_atualizar.setEnabled(False)
        self.tabela.clearSelection()
