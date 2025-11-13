from flask import Flask, jsonify, request
import mysql.connector
import os

app = Flask(__name__)

db_config = {
    "host": "db",
    "user": os.getenv("MYSQL_USER"),
    "password": os.getenv("MYSQL_PASSWORD"),
    "database": os.getenv("MYSQL_DATABASE")
}

@app.route('/')
def index():
    return jsonify({"mensagem": "API Flask está funcionando 🚀"})

@app.route('/usuarios', methods=['GET'])
def listar_usuarios():
    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios")
        usuarios = cursor.fetchall()
    except mysql.connector.Error as e:
        return jsonify({"erro": "Erro ao consultar usuários", "detalhes": str(e)}), 500
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

    return jsonify(usuarios)

@app.route('/usuarios', methods=['POST'])
def criar_usuario():
    dados = request.get_json(silent=True)
    if not dados:
        return jsonify({"erro": "JSON inválido ou ausente"}), 400

    nome = dados.get('nome')
    email = dados.get('email')
    if not nome or not email:
        return jsonify({"erro": "Campos 'nome' e 'email' são obrigatórios"}), 400

    try:
        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (nome, email) VALUES (%s, %s)", (nome, email))
        conn.commit()
    except mysql.connector.Error as e:
        return jsonify({"erro": "Erro ao inserir usuário", "detalhes": str(e)}), 500
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

    return jsonify({"mensagem": "Usuário criado com sucesso!"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
