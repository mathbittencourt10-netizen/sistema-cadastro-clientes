# 📋 Sistema de Cadastro de Clientes

Aplicação desktop desenvolvida em Python com interface gráfica PyQt5 e banco de dados PostgreSQL.  
O sistema permite cadastrar, consultar, atualizar e excluir clientes de forma simples e intuitiva.            

---

## 🚀 Funcionalidades

- ✅ Cadastro de clientes (nome, CPF, e-mail, telefone)
- ✅ Listagem de todos os clientes em tabela
- ✅ Busca por nome em tempo real
- ✅ Edição de dados ao selecionar uma linha
- ✅ Exclusão com confirmação
- ✅ Validação de campos obrigatórios
- ✅ Criação automática da tabela no banco de dados

---

## 🛠️ Tecnologias utilizadas

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyQt5](https://img.shields.io/badge/PyQt5-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)

---

## 📁 Estrutura do projeto

```
sistema-cadastro-clientes/
├── main.py                        # Ponto de entrada da aplicação
├── requirements.txt               # Dependências do projeto
├── config/
│   └── database.py                # Configuração da conexão com PostgreSQL
├── models/
│   └── cliente.py                 # Modelo de dados (dataclass)
├── controllers/
│   └── cliente_controller.py      # Operações CRUD no banco de dados
└── views/
    └── main_window.py             # Interface gráfica com PyQt5
```

---

## ⚙️ Como executar

### Pré-requisitos

- Python 3.10+
- PostgreSQL instalado e em execução

### 1. Clone o repositório

```bash
git clone https://github.com/mathbittencourt10-netizen/sistema-cadastro-clientes.git
cd sistema-cadastro-clientes
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Configure o banco de dados

Edite o arquivo `config/database.py` com suas credenciais do PostgreSQL:

```python
DB_CONFIG = {
    "host": "localhost",
    "database": "clientes_db",   # nome do banco
    "user": "postgres",           # seu usuário
    "password": "sua_senha",      # sua senha
    "port": "5432"
}
```

> A tabela `clientes` é criada automaticamente na primeira execução.

### 4. Execute a aplicação

```bash
python main.py
```

---

## 📸 Interface

A janela principal é dividida em dois painéis:

- **Esquerda:** formulário para cadastro e edição de clientes
- **Direita:** tabela com busca em tempo real e botão de exclusão

---

## 👨‍💻 Autor

**Matheus Bittencourt**  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/matheus-bittencourt-3b31a3177)

                                                           SISTEMA FUNCIONANDO
<img width="952" height="632" alt="Captura de tela 2026-08-04 012723" src="https://github.com/user-attachments/assets/2fe71384-00bd-4303-a394-15961523d0f4" />

<img width="952" height="632" alt="image" src="https://github.com/user-attachments/assets/5678a668-23c2-434f-b48a-a3b558aa95b6" />


