from flask import Flask, render_template, request, send_file
from fpdf import FPDF
from datetime import datetime
import os

app = Flask(__name__)

# ========== FUNÇÕES DE NOTIFICAÇÃO ==========

def salvar_registro(nome, estabelecimento, segmento, cpf, telefone):
    """Salva os dados em arquivo TXT"""
    try:
        with open('registros_contratos.txt', 'a', encoding='utf-8') as f:
            data_hora = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
            f.write(f"{data_hora} | {nome} | {estabelecimento} | {segmento} | {cpf} | {telefone}\n")
        print(f"✅ Registro salvo: {nome}")
        return True
    except Exception as e:
        print(f"❌ Erro ao salvar: {e}")
        return False

def notificar_novo_contrato(nome, estabelecimento, segmento, telefone):
    """Mostra notificação colorida no terminal"""
    try:
        print("\n" + "="*60)
        print("🎉 NOVO CONTRATO GERADO!".center(60))
        print("="*60)
        print(f"👤 Cliente: {nome}")
        print(f"🏢 Empresa: {estabelecimento}")
        print(f"📋 Segmento: {segmento}") 
        print(f"📞 Telefone: {telefone}")
        print(f"⏰ Data/Hora: {datetime.now().strftime('%d/%m/%Y às %H:%M')}")
        print("="*60)
        print("💡 Dica: Verifique o arquivo 'registros_contratos.txt'")
        print("="*60 + "\n")
        return True
    except Exception as e:
        print(f"❌ Erro na notificação: {e}")
        return False

# ========== ROTAS PRINCIPAIS ==========

@app.route('/')
def index():
    return render_template('form.html')

@app.route('/gerar-contrato', methods=['POST'])
def gerar_contrato():
    try:
        # Dados do formulário
        nome = request.form['nome']
        estabelecimento = request.form['estabelecimento']
        segmento = request.form['segmento']
        cpf = request.form['cpf']
        telefone = request.form['telefone']
        
        print(f"📝 Processando contrato para: {nome}")
        
        # 1. Salvar em arquivo
        salvar_registro(nome, estabelecimento, segmento, cpf, telefone)
        
        # 2. Notificar no terminal
        notificar_novo_contrato(nome, estabelecimento, segmento, telefone)
        
        # 3. Gerar PDF COM AS CLAÚSULAS ORIGINAIS
        pdf = FPDF()
        pdf.add_page()
        
        # Cabeçalho
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(0, 10, 'TERMO DE CONTRATO', 0, 1, 'C')
        pdf.ln(10)
        
        # CONTRATO ORIGINAL - EXATAMENTE COMO VOCÊ QUER
        pdf.set_font("Arial", size=12)
        
        texto_contrato = f"""
CONTRATANTE: {nome}, proprietário do estabelecimento {estabelecimento}, 
segmento {segmento}. CPF/Telefone: {cpf} / {telefone}. 
Estou de acordo com esse termo.

        CONTRATADO: TechDev - Desenvolvimento de Soluções Digitais.

CLÁUSULAS:

CLÁUSULA 1 - O contratante se compromete a realizar o pagamento no valor
informado até a data de vencimento acordada. (30 dias após o primeiro pagamento)

CLÁUSULA 2 - O não pagamento poderá resultar na suspensão dos serviços até a regularização.

CLÁUSULA 3 - Este contrato não estabelece vínculo empregatício entre as partes.

CLÁUSULA 4 - O presente contrato poderá ser rescindido a qualquer momento 
(Sem multas de cancelamentos)

CLÁUSULA 5 - DA ALTERAÇÃO DE SERVIÇOS E VALORES:
Qualquer alteração nos serviços prestados ou nos valores deverá ser formalizada por escrito e 
assinada por ambas as partes.



Valor Acordado *R$Value* Mensal - Serviço para Empresa, {estabelecimento}.

Preenchido por: {nome}
Data: {datetime.now().strftime('%d/%m/%Y')}
"""
        pdf.multi_cell(0, 8, texto_contrato)
        
        # Adicionar espaço para assinatura
        pdf.ln(20)
        pdf.cell(0, 10, "_________________________________________", 0, 1)
        pdf.cell(0, 10, "Assinatura do Contratante", 0, 1)
        
        # Salvar PDF
        filename = f"contrato_{nome.replace(' ', '_')}.pdf"
        filepath = os.path.join('temp', filename)
        pdf.output(filepath)
        
        print(f"✅ PDF gerado com sucesso: {filename}")
        
        return send_file(filepath, as_attachment=True, download_name=filename)
        
    except Exception as e:
        print(f"❌ Erro grave: {e}")
        return f"Erro ao processar contrato: {str(e)}"

# ========== PAINEL ADMIN AVANÇADO ==========

@app.route('/admin')
def admin_painel():
    """Painel completo para visualizar contratos"""
    try:
        with open('registros_contratos.txt', 'r', encoding='utf-8') as f:
            registros = f.readlines()
        
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Painel de Contratos - TechDev</title>
            <meta charset="UTF-8">
            <style>
                body { 
                    font-family: Arial, sans-serif; 
                    margin: 0; 
                    padding: 20px;
                    background: linear-gradient(135deg, #8B5CF6, #7C3AED);
                    min-height: 100vh;
                }
                .container {
                    max-width: 1200px;
                    margin: 0 auto;
                    background: white;
                    padding: 30px;
                    border-radius: 15px;
                    box-shadow: 0 20px 40px rgba(0,0,0,0.1);
                }
                h1 { 
                    color: #8B5CF6; 
                    text-align: center;
                    margin-bottom: 10px;
                }
                .subtitle {
                    text-align: center;
                    color: #666;
                    margin-bottom: 30px;
                }
                .stats {
                    background: #8B5CF6;
                    color: white;
                    padding: 20px;
                    border-radius: 10px;
                    margin: 20px 0;
                    text-align: center;
                }
                table { 
                    width: 100%; 
                    border-collapse: collapse; 
                    margin: 20px 0;
                    font-size: 14px;
                }
                th, td { 
                    border: 1px solid #ddd; 
                    padding: 12px; 
                    text-align: left; 
                }
                th { 
                    background-color: #8B5CF6; 
                    color: white; 
                    font-weight: bold;
                    position: sticky;
                    top: 0;
                }
                tr:nth-child(even) { 
                    background-color: #f8f7ff; 
                }
                tr:hover { 
                    background-color: #e9e5ff; 
                    cursor: pointer;
                }
                .btn {
                    background: #8B5CF6;
                    color: white;
                    padding: 12px 24px;
                    border: none;
                    border-radius: 6px;
                    cursor: pointer;
                    font-size: 16px;
                    margin: 10px 5px;
                    text-decoration: none;
                    display: inline-block;
                }
                .btn:hover {
                    background: #7C3AED;
                }
                .btn-export {
                    background: #10B981;
                }
                .btn-export:hover {
                    background: #059669;
                }
                .search-box {
                    padding: 10px;
                    width: 100%;
                    border: 2px solid #8B5CF6;
                    border-radius: 6px;
                    margin: 10px 0;
                    font-size: 16px;
                }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📊 PAINEL DE CONTRATOS</h1>
                <p class="subtitle">TechDev - Desenvolvimento de Soluções Digitais</p>
                
                <div class="stats">
                    <h3>📈 ESTATÍSTICAS</h3>
        """
        
        if registros:
            total_contratos = len(registros)
            hoje = datetime.now().strftime('%d/%m/%Y')
            contratos_hoje = len([r for r in registros if r.startswith(hoje)])
            
            html += f"""
                    <p><strong>Total de Contratos: {total_contratos}</strong></p>
                    <p>Contratos Hoje: {contratos_hoje}</p>
                    <p>Último contrato: {registros[-1].split(' | ')[0] if registros else 'N/A'}</p>
            """
        else:
            html += "<p>Nenhum contrato gerado ainda.</p>"
        
        html += """
                </div>
                
                <div style="text-align: center;">
                    <a href="/admin-export" class="btn btn-export">📥 Exportar CSV</a>
                    <a href="/" class="btn">📝 Ir para Formulário</a>
                </div>
                
                <input type="text" class="search-box" placeholder="🔍 Buscar por nome, empresa, telefone..." onkeyup="filtrarTabela()">
        """
        
        if registros:
            html += """
                <div style="overflow-x: auto;">
                <table id="tabelaContratos">
                    <thead>
                        <tr>
                            <th>Data/Hora</th>
                            <th>Nome</th>
                            <th>Empresa</th>
                            <th>Segmento</th>
                            <th>CPF</th>
                            <th>Telefone</th>
                        </tr>
                    </thead>
                    <tbody>
            """
            
            for registro in reversed(registros):  # Mais recentes primeiro
                dados = registro.strip().split(' | ')
                if len(dados) >= 6:
                    html += f"""
                        <tr>
                            <td>{dados[0]}</td>
                            <td>{dados[1]}</td>
                            <td>{dados[2]}</td>
                            <td>{dados[3]}</td>
                            <td>{dados[4]}</td>
                            <td>{dados[5]}</td>
                        </tr>
                    """
            
            html += """
                    </tbody>
                </table>
                </div>
            """
        else:
            html += """
                <div style="text-align: center; padding: 50px; color: #666;">
                    <h3>📝 Nenhum contrato gerado ainda</h3>
                    <p>Os contratos aparecerão aqui quando os clientes preencherem o formulário.</p>
                </div>
            """
        
        html += """
            </div>
            
            <script>
                function filtrarTabela() {
                    const input = document.querySelector('.search-box');
                    const filter = input.value.toLowerCase();
                    const table = document.getElementById('tabelaContratos');
                    const tr = table.getElementsByTagName('tr');
                    
                    for (let i = 1; i < tr.length; i++) {
                        const td = tr[i].getElementsByTagName('td');
                        let found = false;
                        
                        for (let j = 0; j < td.length; j++) {
                            if (td[j]) {
                                if (td[j].textContent.toLowerCase().indexOf(filter) > -1) {
                                    found = true;
                                    break;
                                }
                            }
                        }
                        
                        tr[i].style.display = found ? '' : 'none';
                    }
                }
            </script>
        </body>
        </html>
        """
        return html
        
    except Exception as e:
        return f"<p>Erro ao carregar painel: {str(e)}</p>"

@app.route('/admin-export')
def exportar_contratos():
    """Exporta todos os registros em CSV"""
    try:
        with open('registros_contratos.txt', 'r', encoding='utf-8') as f:
            registros = f.readlines()
        
        csv_content = "Data;Nome;Empresa;Segmento;CPF;Telefone\n"
        for registro in registros:
            dados = registro.strip().split(' | ')
            if len(dados) >= 6:
                csv_content += f"{dados[0]};{dados[1]};{dados[2]};{dados[3]};{dados[4]};{dados[5]}\n"
        
        from flask import Response
        response = Response(csv_content, mimetype='text/csv; charset=utf-8')
        response.headers['Content-Disposition'] = 'attachment; filename=contratos_techdev.csv'
        return response
        
    except Exception as e:
        return f"Erro ao exportar: {str(e)}"

if __name__ == '__main__':
    # Criar pastas necessárias
    if not os.path.exists('temp'):
        os.makedirs('temp')
    
    print("\n" + "🚀" * 50)
    print("🚀 SISTEMA DE CONTRATOS TECHDEV INICIADO!")
    print("🚀" * 50)
    print("📝 Formulário: http://localhost:5000")
    print("📊 Painel Admin: http://localhost:5000/admin") 
    print("📞 Notificações aparecerão aqui no terminal")
    print("💾 Registros salvos em: registros_contratos.txt")
    print("🚀" * 50 + "\n")
    
    app.run(debug=True)
