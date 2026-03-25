from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)
DATABASE = 'estoque.db'

def init_db():
    """Cria a tabela de sapatos se ela não existir."""
    with sqlite3.connect(DATABASE) as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS sapatos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                modelo TEXT NOT NULL,
                marca TEXT NOT NULL,
                preco REAL NOT NULL
            )
        ''')
    print("Banco de dados inicializado.")

def criarSapato():
    print("oi")


@app.route('/sapatos', methods=['GET'])
def listar_sapatos():
    with sqlite3.connect(DATABASE) as conn:
        conn.row_factory = sqlite3.Row  # Permite acessar colunas pelo nome
        cursor = conn.cursor()
        sapatos = cursor.execute("SELECT * FROM sapatos").fetchall()
        
    resultado = [dict(row) for row in sapatos]
    criarSapato()
    return jsonify(resultado)
    

@app.route('/sapatos', methods=['POST'])
def criar_sapato():
    dados = request.json
    with sqlite3.connect(DATABASE) as conn:
        cursor = conn.cursor()
    
        cursor.execute(
            "INSERT INTO sapatos (modelo, marca, preco) VALUES (?, ?, ?)",
            (dados['modelo'], dados['marca'], dados['preco'])
        )
 
       
        conn.commit()
    return jsonify({"mensagem": "Sapato salvo com sucesso!"}), 201

@app.route('/sapatos/<int:id>', methods=['PUT'])
def atualizar_sapato(id):
    
    dados = request.json
    with sqlite3.connect(DATABASE) as conn:
        conn.execute(
            "UPDATE sapatos SET modelo=?, marca=?, preco=? WHERE id=?",
            (dados['modelo'], dados['marca'], dados['preco'], id)
        )
        conn.commit()
    return jsonify({"mensagem": "Sapato atualizado!"}), 201

@app.route('/sapatos/<int:id>', methods=['DELETE'])
def deletar_sapato(id):
   
    with sqlite3.connect(DATABASE) as conn:
        conn.execute("DELETE FROM sapatos WHERE id=?", (id,))
        conn.commit()
    return jsonify({"mensagem": "Sapato removido!"})

@app.route('/excluir_todos', methods=['DELETE'])
def excluir_todos():
   
    with sqlite3.connect(DATABASE) as conn:
        conn.execute("DELETE FROM sapatos")
        conn.commit()
    return jsonify({"mensagem": " Todos Sapatos removidos!"})



if __name__ == '__main__':
    init_db()
    app.run(debug=True)