"""
Servidor HTTP integrado para o Restaurante Sabor & Brasa
Conecta o frontend index.html diretamente com os arquivos clientes.json e pedidos.json
"""
import http.server
import json
import os
import urllib.parse

# Importa as funções de análise estatística feitas com Pandas e NumPy
from analise import (
    ranking_clientes,
    receita_por_tipo_e_unidade,
    resumo_vendas,
    taxa_de_entrega_arrecadada,
    vendas_por_unidade,
)
# Importa o dicionário de gráficos gerados com Plotly
from graficos import GRAFICOS_DISPONIVEIS

PORT = 8000
ARQUIVO_CLIENTES = "clientes.json"
ARQUIVO_PEDIDOS = "pedidos.json"

class RestaurantAPIHandler(http.server.SimpleHTTPRequestHandler):
    def responder_json(self, dados, status=200):
        """Envia uma resposta HTTP com os dados convertidos para JSON."""
        # default=int converte números inteiros do Pandas/NumPy (ex.: int64) para int comum
        corpo = json.dumps(dados, ensure_ascii=False, default=int).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.end_headers()
        self.wfile.write(corpo)
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        
        # API: Obter todos os clientes de clientes.json
        if parsed.path == '/api/clientes':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            if os.path.exists(ARQUIVO_CLIENTES):
                with open(ARQUIVO_CLIENTES, 'r', encoding='utf-8') as f:
                    self.wfile.write(f.read().encode('utf-8'))
            else:
                self.wfile.write(b'[]')
            return

        # API: Obter todos os pedidos de pedidos.json
        elif parsed.path == '/api/pedidos':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            if os.path.exists(ARQUIVO_PEDIDOS):
                with open(ARQUIVO_PEDIDOS, 'r', encoding='utf-8') as f:
                    self.wfile.write(f.read().encode('utf-8'))
            else:
                self.wfile.write(b'[]')
            return

        # Rotas GET que chamam as análises estatísticas do arquivo analise.py
        rotas_analise = {
            '/api/vendas/resumo': resumo_vendas,      # KPIs gerais e estatísticas das vendas
            '/api/vendas/unidades': vendas_por_unidade,  # Faturamento e ticket médio por unidade
            '/api/vendas/ranking': ranking_clientes,  # Top clientes por gasto total (VIP/Regular)
            '/api/vendas/taxas': taxa_de_entrega_arrecadada,  # Total de taxa arrecadada e pedidos sem taxa
            '/api/vendas/receita-tipo-unidade': receita_por_tipo_e_unidade,  # Receita cruzada por unidade e tipo
        }
        if parsed.path in rotas_analise:
            # Executa a função correspondente ao endereço pedido e envia a resposta em JSON
            self.responder_json(rotas_analise[parsed.path]())
            return

        # Rota dinâmica GET /api/graficos/{nome} para devolver figuras Plotly em JSON
        if parsed.path.startswith('/api/graficos/'):
            nome = parsed.path[len('/api/graficos/'):].strip('/')
            if nome in GRAFICOS_DISPONIVEIS:
                self.responder_json(GRAFICOS_DISPONIVEIS[nome]())
            else:
                self.responder_json(
                    {
                        "erro": f"Gráfico '{nome}' não encontrado.",
                        "disponiveis": sorted(GRAFICOS_DISPONIVEIS.keys()),
                    },
                    status=404,
                )
            return

        # Servir index.html na raiz
        if parsed.path == '/':
            self.path = '/index.html'

        super().do_GET()

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)

        # API: Adicionar novo cliente em clientes.json
        if parsed.path == '/api/clientes':
            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length).decode('utf-8')
            novo_cliente = json.loads(body)

            clientes = []
            if os.path.exists(ARQUIVO_CLIENTES):
                with open(ARQUIVO_CLIENTES, 'r', encoding='utf-8') as f:
                    clientes = json.load(f)

            # Insere no início da lista
            clientes.insert(0, novo_cliente)
            with open(ARQUIVO_CLIENTES, 'w', encoding='utf-8') as f:
                json.dump(clientes, f, ensure_ascii=False, indent=2)

            self.send_response(201)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps({'status': 'ok', 'cliente': novo_cliente}, ensure_ascii=False).encode('utf-8'))
            print(f"[API] Cliente {novo_cliente.get('nome')} salvo com sucesso em {ARQUIVO_CLIENTES}")
            return

        # API: Sobrescrever base completa de clientes.json
        elif parsed.path == '/api/salvar-todos-clientes':
            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length).decode('utf-8')
            todos_clientes = json.loads(body)
            with open(ARQUIVO_CLIENTES, 'w', encoding='utf-8') as f:
                json.dump(todos_clientes, f, ensure_ascii=False, indent=2)

            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps({'status': 'ok', 'total': len(todos_clientes)}, ensure_ascii=False).encode('utf-8'))
            print(f"[API] Base atualizada: {len(todos_clientes)} clientes gravados em {ARQUIVO_CLIENTES}")
            return

        self.send_error(404, "Rota nao encontrada")

    def do_PUT(self):
        parsed = urllib.parse.urlparse(self.path)
        # API: Atualizar cliente existente em clientes.json
        if parsed.path.startswith('/api/clientes/'):
            cpf = parsed.path.split('/')[-1]
            length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(length).decode('utf-8')
            dados_atualizados = json.loads(body)

            clientes = []
            if os.path.exists(ARQUIVO_CLIENTES):
                with open(ARQUIVO_CLIENTES, 'r', encoding='utf-8') as f:
                    clientes = json.load(f)

            encontrado = False
            for i, c in enumerate(clientes):
                if c.get('cpf') == cpf:
                    clientes[i].update(dados_atualizados)
                    encontrado = True
                    break

            if encontrado:
                with open(ARQUIVO_CLIENTES, 'w', encoding='utf-8') as f:
                    json.dump(clientes, f, ensure_ascii=False, indent=2)
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.end_headers()
                self.wfile.write(json.dumps({'status': 'ok', 'cpf': cpf}, ensure_ascii=False).encode('utf-8'))
                print(f"[API] Cliente CPF {cpf} atualizado em {ARQUIVO_CLIENTES}")
            else:
                self.send_error(404, "Cliente nao encontrado")
            return

        self.send_error(404)

    def do_DELETE(self):
        parsed = urllib.parse.urlparse(self.path)
        # API: Excluir cliente de clientes.json
        if parsed.path.startswith('/api/clientes/'):
            cpf = parsed.path.split('/')[-1]
            clientes = []
            if os.path.exists(ARQUIVO_CLIENTES):
                with open(ARQUIVO_CLIENTES, 'r', encoding='utf-8') as f:
                    clientes = json.load(f)

            novos_clientes = [c for c in clientes if c.get('cpf') != cpf]
            with open(ARQUIVO_CLIENTES, 'w', encoding='utf-8') as f:
                json.dump(novos_clientes, f, ensure_ascii=False, indent=2)

            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.end_headers()
            self.wfile.write(json.dumps({'status': 'ok', 'excluido': cpf, 'restantes': len(novos_clientes)}, ensure_ascii=False).encode('utf-8'))
            print(f"[API] Cliente CPF {cpf} removido de {ARQUIVO_CLIENTES}")
            return

        self.send_error(404)

if __name__ == '__main__':
    print("=" * 60)
    print(f" Servidor Restaurante Sabor & Brasa Iniciado!")
    print(f" Sincronizando em tempo real com clientes.json e pedidos.json")
    print(f" Abra no seu navegador: http://localhost:{PORT}")
    print("=" * 60)
    try:
        server = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), RestaurantAPIHandler)
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor finalizado.")
