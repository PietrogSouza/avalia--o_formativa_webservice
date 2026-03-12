from flask import Flask, redirect, render_template, request
import mysql.connector
from model.requisitos import capturar_requisitos, adicionar_requisito, deletar_requisito, alterar_status

app = Flask(__name__)

@app.route("/")
@app.route("/home", methods=["GET"])
def pagina_principal():
    return render_template("index.html")


@app.route("/requisitos")
def pagina_requisitos():
    requisitos = capturar_requisitos()
    return render_template("requisitos.html", requisitos = requisitos)

@app.route("/requisitos/post", methods=["POST"])
def api_inserir_requisito():
    descricao = request.form.get("input_descricao")
    nivel = request.form.get("select_nivel")
    valor = request.form.get("input_valor")
    if adicionar_requisito(descricao, nivel, valor):
        return redirect("/requisitos")
    else:
        return "ERRO AO ADICIONAR REQUISITO"
    
    
@app.route("/requisitos/delete/<codigo>")
def excluir_musica(codigo):
    if deletar_requisito(codigo):
        return redirect("/requisitos")
    else:
        return "Erro"
    
@app.route("/requisitos/situacao/<status>/<codigo>")
def mudar_situacao(status:str, codigo:int):
    if alterar_status(status, codigo):
        return redirect("/requisitos")
    else:
        return "ERRO"

    



if __name__ == "__main__":
    app.run(debug=True)