import psycopg2
import hashlib

# Configurações de conexão


origem = {
    "dbname": "webdb",
    "user": "avnadmin",
    "password": "AVNS_ZoeOEvIAezxhBWDKyRG",
    "host": "hivemind-dataset01-hivemind-dataset01.l.aivencloud.com",
    "port": "11888"
}


# ======== Função utilitária ========
def gerar_id(texto: str) -> int:
    """Gera um ID numérico único com base em um texto."""
    return int(hashlib.md5(texto.encode()).hexdigest(), 16) % (10**9)

# ======== Função principal ========
def migrar_dados():
    conn_origem = None
    conn_destino = None
    cur_origem = None
    cur_destino = None

    try:
        conn_origem = psycopg2.connect(**origem)
        conn_destino = psycopg2.connect(**destino)
        cur_origem = conn_origem.cursor()
        cur_destino = conn_destino.cursor()

        # ========== COMPANY → LOGIN ==========
        cur_origem.execute("SELECT cnpj, registrant_cpf, name FROM company")
        for cnpj, registrant_cpf, name in cur_origem.fetchall():
            id_login = gerar_id(cnpj)
            cur_destino.execute("""
                INSERT INTO login (id_login, des_cnpj, des_senha, des_cadastrante, des_email)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (id_login) DO NOTHING
            """, (id_login, cnpj, '1234', registrant_cpf, f'{name.lower().replace(" ", "")}@empresa.com'))

        # ========== WORKER → TRABALHADOR ==========
        cur_origem.execute("SELECT cpf, role, sector, name, login_email, login_password, cnpj_company FROM worker")
        for cpf, role, sector, name, email, senha, cnpj_company in cur_origem.fetchall():
            id_trabalhador = gerar_id(cpf)
            cur_destino.execute("""
                INSERT INTO trabalhador (id_trabalhador, des_tipo_perfil, des_login, des_senha, des_setor, des_imagem)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (id_trabalhador) DO NOTHING
            """, (id_trabalhador, role, email, senha, sector, 'https://imgur.com/default.png'))

        # ========== PLANT → MAQUINA ==========
        cur_origem.execute("SELECT cnpj, cnae, address_number, address_cep FROM plant")
        for cnpj, cnae, numero, cep in cur_origem.fetchall():
            id_maquina = gerar_id(cnpj)
            cur_destino.execute("""
                INSERT INTO maquina (id_maquina, des_nome, des_tipo, des_setor, des_maquina, des_status_operacional, nivel_confianca)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id_maquina) DO NOTHING
            """, (id_maquina, f"Máquina {numero}", cnae, "Produção", f"CEP: {cep}", "Operacional", 90))

        # ========== PLAN → MANUTENÇÃO ==========
        cur_origem.execute("SELECT id, name, description, duration FROM plan")
        for id_, name, description, duration in cur_origem.fetchall():
            cur_destino.execute("""
                INSERT INTO manutencao (id_manutencao, id_maquina, id_usuario, des_acao_realizada, des_setor, hora_inicio, hora_fim)
                VALUES (%s, NULL, NULL, %s, %s, '08:00', '09:00')
                ON CONFLICT (id_manutencao) DO NOTHING
            """, (id_, f'Plano {name} - {description}', f'Duração {duration} dias'))

        # ========== PAYMENT → REGISTRO_PARADAS ==========
        cur_origem.execute("SELECT id, method, status, deadline, value FROM payment")
        for id_, method, status, deadline, value in cur_origem.fetchall():
            cur_destino.execute("""
                INSERT INTO registro_paradas (id_registro_paradas, hora_inicio, hora_fim, id_maquina, id_manutencao, id_usuario, dt_parada, des_setor, des_parada)
                VALUES (%s, '08:00', '10:00', NULL, NULL, NULL, %s, %s, %s)
                ON CONFLICT (id_registro_paradas) DO NOTHING
            """, (id_, deadline, 'Financeiro', f'{method} - {status} - R$ {value}'))

        conn_destino.commit()
        print("Migração concluída com sucesso!")

    except Exception as e:
        if conn_destino:
            conn_destino.rollback()
        print("Erro durante a migração:", e)
    finally:
        if cur_origem:
            cur_origem.close()
        if cur_destino:
            cur_destino.close()
        if conn_origem:
            conn_origem.close()
        if conn_destino:
            conn_destino.close()

# ======== Execução ========
if __name__ == "__main__":
    migrar_dados()
