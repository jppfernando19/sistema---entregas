import sqlite3

# Conexão com banco de dados
con = sqlite3.connect("sistema_entregas.db")
cursor = con.cursor()

# Criação das tabelas
cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    endereco TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS entregadores (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    veiculo TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS pedidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER,
    entregador_id INTEGER,
    status TEXT DEFAULT 'Pendente',
    FOREIGN KEY(cliente_id) REFERENCES clientes(id),
    FOREIGN KEY(entregador_id) REFERENCES entregadores(id)
)
""")

# Funções do sistema
def cadastrar_cliente(nome, endereco):
    cursor.execute("INSERT INTO clientes (nome, endereco) VALUES (?, ?)", (nome, endereco))
    con.commit()
    print("Cliente cadastrado com sucesso!")

def cadastrar_entregador(nome, veiculo):
    cursor.execute("INSERT INTO entregadores (nome, veiculo) VALUES (?, ?)", (nome, veiculo))
    con.commit()
    print("Entregador cadastrado com sucesso!")

def criar_pedido(cliente_id, entregador_id):
    cursor.execute("INSERT INTO pedidos (cliente_id, entregador_id) VALUES (?, ?)", (cliente_id, entregador_id))
    con.commit()
    print("Pedido criado com sucesso!")

def atualizar_status(pedido_id, novo_status):
    cursor.execute("UPDATE pedidos SET status=? WHERE id=?", (novo_status, pedido_id))
    con.commit()
    print("Status atualizado!")

def listar_pedidos():
    cursor.execute("""
    SELECT pedidos.id, clientes.nome, entregadores.nome, pedidos.status
    FROM pedidos
    JOIN clientes ON pedidos.cliente_id = clientes.id
    JOIN entregadores ON pedidos.entregador_id = entregadores.id
    """)
    for linha in cursor.fetchall():
        print(linha)

# Exemplo de uso
if __name__ == "__main__":
    cadastrar_cliente("João Silva", "Rua A, 123")
    cadastrar_entregador("Carlos Souza", "Moto")
    criar_pedido(1, 1)
    listar_pedidos()
    atualizar_status(1, "Em rota")
    listar_pedidos()
