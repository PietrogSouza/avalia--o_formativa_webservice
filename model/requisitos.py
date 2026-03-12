from database.conexao import conectar

def capturar_requisitos():
    conexao, cursor = conectar()

    cursor.execute("""
                   
                      SELECT cod_requisito, descricao, nivel, valor, situacao FROM tb_requisitos;
                   
                   """)
    
    requisitos = cursor.fetchall()
    conexao.close()
    return requisitos



def adicionar_requisito(descricao:str, nivel:str, valor:float) -> bool:

    try:
        conexao, cursor = conectar()

        cursor.execute("""
                       
                        INSERT INTO tb_requisitos
                            (descricao, nivel, valor, situacao)
                        VALUES
                            (%s, %s, %s, "Pendente");
                       
                        """,
                        [descricao, nivel, valor]
                        )
        
        conexao.commit()
        conexao.close()

        return True
    except Exception as erro:
        print(erro)
        return False
    
def deletar_requisito(codigo:int):
    conexao, cursor = conectar()
    
    try:
        cursor.execute("""
                            DELETE FROM tb_requisitos WHERE cod_requisito = %s
                        
                        """,
                        [codigo]
                        )
        
        conexao.commit()
        conexao.close()
        return True
    except Exception as erro:
        print(erro)
        return False
    
def alterar_status(status:str, codigo:int) -> bool:
    try:
        if status == "Pendente":
            conexao, cursor = conectar()
            cursor.execute("""
                            UPDATE tb_requisitos
                            SET situacao = "Resolvido"
                            WHERE cod_requisito = %s
                            
                        """,
                        [codigo])
            conexao.commit()
            conexao.close()
            return True
        else:
            conexao, cursor = conectar()
            cursor.execute("""  
                            UPDATE tb_requisitos
                            SET situacao = "Pendente"
                            WHERE cod_requisito = %s
                        
                            """,
                            [codigo])
            conexao.commit()
            conexao.close()
            return True
    except Exception as erro:
        print(erro)
        return False
    
