import io
from django.http import HttpResponseRedirect, HttpResponse
from django.core.files.base import ContentFile
from django.urls import reverse
from fpdf import FPDF
from datetime import datetime, timedelta, time
from django.views.generic import TemplateView
from django.shortcuts import render
from django.shortcuts import redirect, get_object_or_404
import os
from django.conf import settings
from django.db.models import Sum, F, Avg
from django.db.models.functions import Coalesce


from caminhoes.models import Caminhao
from estoque.models import Estoque
from faturamentos.models import Faturamento
from paradasemotivos.models import Paradas
from produtos.models import Produto
from qualidades.models import Qualidade
from rendimentos.models import Rendimento
from producoes.models import Producoe
from relatorios.models import RelatorioGerado


def home(request):
    relatorios = RelatorioGerado.objects.all().order_by("-data_relatorio")
    return render(request, "home.html", {"relatorios": relatorios})


def gerar_relatorio(request):
    # ✅ Pega a data do template
    data_str = request.GET.get("data")
    if not data_str:
        return HttpResponse("Data não informada.", status=400)
    try:
        data = datetime.strptime(data_str, "%Y-%m-%d").date()
    except ValueError:
        return HttpResponse("Data inválida", status=400)

    # 🔹 busca os registros em cada app
    caminhoes = Caminhao.objects.filter(data_relatorio=data)
    estoque = Estoque.objects.filter(data_relatorio=data)
    faturamento = Faturamento.objects.filter(data_relatorio=data)
    paradas = Paradas.objects.filter(data_relatorio=data)
    produtos = Produto.objects.filter(data_relatorio=data)
    qualidade = Qualidade.objects.filter(data_relatorio=data)
    rendimento = Rendimento.objects.filter(data_relatorio=data)
    

    # Define início e fim do dia
    inicio_dia = datetime.combine(data, datetime.min.time())
    fim_dia = inicio_dia + timedelta(days=1)

    # 🔹 gera PDF com FPDF
    pdf = FPDF()
    pdf.add_page()
    # --- Logo ---
    logo_path = os.path.join(settings.BASE_DIR, 'app', 'static', 'images', 'logo_polpanorte.jpg')
    if os.path.exists(logo_path):
        pdf.image(logo_path, x=10, y=10, w=25)
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, f"Boletim Industrial - {data.strftime('%d/%m/%Y')}", ln=True, align="C")

    data_formatada = data.strftime('%d/%m/%Y')
    hora_formatada = datetime.now().strftime('%H:%M')
    dia_juliano = data.timetuple().tm_yday
    ano_iso, semana_iso, dia_semana_iso = data.isocalendar()
    pdf.ln()

    pdf.set_font("Arial", '', 10)
    largura_coluna = (pdf.w - 20) / 4
    pdf.set_fill_color(230, 230, 230)
    pdf.cell(largura_coluna, 4, "Data", border=1, align='C', fill=True)
    #pdf.cell(largura_coluna, 4, "Hora", border=1, align='C', fill=True)
    pdf.cell(largura_coluna, 4, "Dia", border=1, align='C', fill=True)
    pdf.cell(largura_coluna, 4, "Semana", border=1, align='C', fill=True)
    pdf.cell(largura_coluna, 4, "Mês Safra", border=1, align='C', fill=True)
    pdf.ln()
    pdf.cell(largura_coluna, 4, data_formatada, border=1, align='C')
    #pdf.cell(largura_coluna, 4, hora_formatada, border=1, align='C')
    pdf.cell(largura_coluna, 4, str(dia_juliano), border=1, align='C')
    pdf.cell(largura_coluna, 4, str(semana_iso), border=1, align='C')
    pdf.cell(largura_coluna, 4, str(data.month), border=1, align='C')
    pdf.ln(10)


    # --- Tabela resumida diária ---
    pdf.set_font("Arial", 'B', 10)
    largura_coluna = (pdf.w - 20) / 5
    pdf.set_fill_color(200, 200, 200)
    pdf.cell(largura_coluna, 4, "Qtd Lata", border=1, align='C', fill=True)
    pdf.cell(largura_coluna, 4, "Rendimento (%)", border=1, align='C', fill=True)
    pdf.cell(largura_coluna, 4, "Sólidos (%)", border=1, align='C', fill=True)
    pdf.cell(largura_coluna, 4, "Borra", border=1, align='C', fill=True)
    pdf.cell(largura_coluna, 4, "Custo R$", border=1, align='C', fill=True)
    pdf.ln()
    pdf.set_font("Arial", '', 9)

    valores = Produto.objects.filter(data_relatorio=data).aggregate(
        total_lzeppone=Sum('fruto_lzeppone'),
        total_belofruto=Sum('fruto_belofruto'),
        total_amapa=Sum('fruto_amapa'),
        total_tapajos=Sum('fruto_tapajos'),
        total_organico=Sum('fruto_organico'),
        total_convencional=Sum('fruto_convencional'),
        )

    entrada_fruto_total = sum(v or 0 for v in valores.values())
    entrada_fruto_total = entrada_fruto_total // 14
    entrada_fruto_total = f"{entrada_fruto_total:,}".replace(",",".")

    despolpamento = Rendimento.objects.filter(data_relatorio=data)
    despolpamento_diario = despolpamento.order_by('-data_relatorio').values_list('despolpamento', flat=True).first() or 0
    despolpamento_diario = round(despolpamento_diario, 2)

    qualidade = Qualidade.objects.filter(data_relatorio=data).first()
    if qualidade:
        solido = round(qualidade.solido or 0, 2)
        borra = round(qualidade.borra or 0, 2)
    else:
        solido = 0
        borra = 0


# Soma todos os Producoe do dia que contenham "polpa" no nome do produto
    soma_polpa = sum(
        p.calcular_soma
        for p in Producoe.objects.filter(data_relatorio=data, produto__produto__icontains="POLPA")
    )  # inteiro

# Busca valores do Produto (se não achar, já volta 0)
    valor_preco_medio = float(
        Produto.objects.filter(data_relatorio=data)
        .values_list("preco_medio", flat=True)
        .first() or 0
    )
    valor_ggf = float(
        Produto.objects.filter(data_relatorio=data)
        .values_list("ggf", flat=True)
        .first() or 0
    )

    # Soma as entradas de frutos individuais (inteiro)
    valores_fruto = Produto.objects.filter(data_relatorio=data).aggregate(
        total_lzeppone=Sum('fruto_lzeppone'),
        total_belofruto=Sum('fruto_belofruto'),
        total_amapa=Sum('fruto_amapa'),
        total_tapajos=Sum('fruto_tapajos'),
        total_organico=Sum('fruto_organico'),
        total_convencional=Sum('fruto_convencional'),
    )
    entrada_fruto = sum(int(v or 0) for v in valores_fruto.values())  # inteiro
    entrada_fruto = entrada_fruto // 14

    # Cálculo do valor médio
    if soma_polpa > 0:
        calcula_valor_medio_num = (valor_preco_medio * entrada_fruto) / soma_polpa + valor_ggf
    else:
        calcula_valor_medio_num = 0.0

    # Formata para exibir no PDF
    calcula_valor_medio = f"{calcula_valor_medio_num:.2f}"

    # Linha de dados
    pdf.cell(largura_coluna, 6, str(entrada_fruto_total), border=1, align='C')
    pdf.cell(largura_coluna, 6, str(despolpamento_diario), border=1, align='C')
    pdf.cell(largura_coluna, 6, str(solido), border=1, align='C')
    pdf.cell(largura_coluna, 6, str(borra), border=1, align='C')
    pdf.cell(largura_coluna, 6, str(calcula_valor_medio), border=1, align='C')
    pdf.ln(10)

    # --- Definição da função ---
    def add_vertical_section(pdf, titulo, queryset, labels_fields=None, calc_type='sum', data=None):
        if data is None:
            raise ValueError("É necessário informar o parâmetro 'data'")

        pdf.set_font("Arial", 'B', 8)
        pdf.cell(0, 8, titulo.upper(), ln=True, align="C")
        pdf.ln(1)

        is_caminhao = titulo.lower() == "caminhões"
        is_observacao = titulo.lower().startswith("paradas")

        # Colunas e larguras
        if is_caminhao:
            colunas = ["ITEM", "DIÁRIO", "SEMANAL", "MENSAL"]
            larguras = [70, 40, 40, 40]
        elif is_observacao:
            colunas = ["Observação"]
            larguras = [pdf.w - 20]
        else:
            colunas = ["ITEM", "DIÁRIO", "SEMANAL", "MENSAL"]
            larguras = [70, 40, 40, 40]

        # Cabeçalho
        pdf.set_fill_color(46, 28, 71)
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Arial", 'B', 8)
        for col, largura in zip(colunas, larguras):
            pdf.cell(largura, 6, col, border=1, align='C', fill=True)
        pdf.ln()

        pdf.set_text_color(0, 0, 0)
        pdf.set_font("Arial", '', 8)

        # Períodos de referência
        from datetime import timedelta, time
        semana_inicio = data - timedelta(days=data.weekday())
        mes_inicio = data.replace(day=1)

        # Função utilitária
        def formatar_valor(val):
            if val is None:
                return "0"
            if isinstance(val, str) and val.endswith('%'):
                return val
            if isinstance(val, (int, float)):
                return f"{val:,}".replace(",", ".")
            return str(val)

        # Função para cálculo acumulado
        def calcular_valor_acumulado(objetos, field, calc_type):
            valores = []
            for r in objetos:
                if field == "total_fruto":
                    val = (
                        (r.fruto_lzeppone or 0) +
                        (r.fruto_belofruto or 0) +
                        (r.fruto_amapa or 0) +
                        (r.fruto_tapajos or 0) +
                        (r.fruto_organico or 0) +
                        (r.fruto_convencional or 0)
                    )
                else:
                    val = getattr(r, field, None)

                if val is None or isinstance(val, time):
                    continue
                elif isinstance(val, str) and val.endswith('%'):
                    try:
                        valores.append(float(val.replace('%', '').replace(',', '.')))
                    except:
                        continue
                elif isinstance(val, (int, float)):
                    valores.append(val)

            if not valores:
                return "0"
            if calc_type == 'sum':
                return formatar_valor(sum(valores))
            elif calc_type == 'avg':
                return formatar_valor(round(sum(valores) / len(valores), 2))
            return "0"


        # === 1) Caminhões ===
        if is_caminhao:
            # Quantidade de caminhões
            val_diario = queryset.filter(data_relatorio=data).count()
            val_semanal = queryset.filter(data_relatorio__range=(semana_inicio, data)).count()
            val_mensal = queryset.filter(data_relatorio__range=(mes_inicio, data)).count()

            pdf.set_font("Arial", '', 8)
            pdf.cell(70, 6, "Caminhões", border=1)
            pdf.cell(40, 6, str(val_diario), border=1, align="C")
            pdf.cell(40, 6, str(val_semanal), border=1, align="C")
            pdf.cell(40, 6, str(val_mensal), border=1, align="C")
            pdf.ln()

        # === 2) Observações ===
        elif is_observacao:
            if not queryset.exists():
                pdf.cell(larguras[0], 6, "Nenhum dado encontrado.", border=1, align='C')
                pdf.ln()
            else:
                for reg in queryset:
                    pdf.multi_cell(larguras[0], 6, str(reg.texto or "-"), border=1, align='L')
                    pdf.ln(1)

        # === 3) Estoque ===
        elif titulo.lower() == "estoque":
            produtos = {}
            for r in queryset:
                nome = str(r.produto)
                if nome not in produtos:
                    produtos[nome] = []
                produtos[nome].append(r)

            for produto, registros_produto in produtos.items():
                diario_objs = [r for r in registros_produto if r.data_relatorio == data]
                val_diario = calcular_valor_acumulado(diario_objs, "valor_estoque", calc_type)

                semana_objs = [r for r in registros_produto if semana_inicio <= r.data_relatorio <= data]
                val_semanal = calcular_valor_acumulado(semana_objs, "valor_estoque", calc_type)

                mes_objs = [r for r in registros_produto if mes_inicio <= r.data_relatorio <= data]
                val_mensal = calcular_valor_acumulado(mes_objs, "valor_estoque", calc_type)

                pdf.set_font("Arial", '', 8)
                pdf.cell(70, 6, produto, border=1)
                pdf.cell(40, 6, str(val_diario or "-"), border=1, align="C")
                pdf.cell(40, 6, str(val_semanal or "-"), border=1, align="C")
                pdf.cell(40, 6, str(val_mensal or "-"), border=1, align="C")
                pdf.ln()

        elif titulo.lower() == "comercializações":
            produtos = {}
            for r in queryset:
                nome = str(r.produto)
                if nome not in produtos:
                    produtos[nome] = []
                produtos[nome].append(r)

            for produto, registros_produto in produtos.items():
                diario_objs = [r for r in registros_produto if r.data_relatorio == data]
                val_diario = calcular_valor_acumulado(diario_objs, "valor_comercial", calc_type)

                semana_objs = [r for r in registros_produto if semana_inicio <= r.data_relatorio <= data]
                val_semanal = calcular_valor_acumulado(semana_objs, "valor_comercial", calc_type)

                mes_objs = [r for r in registros_produto if mes_inicio <= r.data_relatorio <= data]
                val_mensal = calcular_valor_acumulado(mes_objs, "valor_comercial", calc_type)

                pdf.set_font("Arial", '', 8)
                pdf.cell(70, 6, produto, border=1)
                pdf.cell(40, 6, str(val_diario or "-"), border=1, align="C")
                pdf.cell(40, 6, str(val_semanal or "-"), border=1, align="C")
                pdf.cell(40, 6, str(val_mensal or "-"), border=1, align="C")
                pdf.ln()

        # === 4) Demais seções ===
        else:
            tem_produto = any(label.lower() == "produto" for label, _ in labels_fields)

            if tem_produto:
                agrupado_por_produto = {}
                for registro in queryset:
                    chave = str(getattr(registro, "produto", "Sem Produto"))
                    if chave not in agrupado_por_produto:
                        agrupado_por_produto[chave] = []
                    agrupado_por_produto[chave].append(registro)
            else:
                agrupado_por_produto = {"__unico__": list(queryset)}

            for produto, registros_produto in agrupado_por_produto.items():
                if tem_produto:
                    pdf.set_font("Arial", 'B', 8)
                    pdf.cell(sum(larguras), 6, f"{produto}", border=1, align='L')
                    pdf.ln()
                    pdf.set_font("Arial", '', 8)

                for label, field in labels_fields:
                    if label.lower() == "produto":
                        continue

                    # Campos texto → só diário
                    if field in ["ecoli", "bolor_levedura", "staphy", "enterobacteria", "pasteurizado"]:
                        diario_objs = [r for r in registros_produto if r.data_relatorio == data]
                        if diario_objs:
                            valor = getattr(diario_objs[0], field, "-")
                            if field == "pasteurizado":
                                val_diario = "Sim" if valor else "Não"
                            else:
                                val_diario = valor
                        else:
                            val_diario = "-"
                        val_semanal = "-"
                        val_mensal = "-"
                    else:
                        # Numéricos → acumulam
                        diario_objs = [r for r in registros_produto if r.data_relatorio == data]
                        val_diario = calcular_valor_acumulado(diario_objs, field, calc_type)

                        semana_objs = [r for r in registros_produto if semana_inicio <= r.data_relatorio <= data]
                        val_semanal = calcular_valor_acumulado(semana_objs, field, calc_type)

                        mes_objs = [r for r in registros_produto if mes_inicio <= r.data_relatorio <= data]
                        val_mensal = calcular_valor_acumulado(mes_objs, field, calc_type)

                    valores = [label, val_diario, val_semanal, val_mensal]
                    for i, val in enumerate(valores):
                        align = 'C' if i > 0 else 'L'
                        pdf.cell(larguras[i], 6, str(val), border=1, align=align)
                    pdf.ln()

                pdf.ln(2)

        pdf.ln(4)


    # --- Seções ---
    # Entrada de Fruto
    entradas = Produto.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Entrada de Fruto",
        entradas,
        labels_fields=[
            ("Entrada do Fruto Total (KG)", "total_fruto"),
            ("Entrada do Fruto LZeppone (KG)", "fruto_lzeppone"),
            ("Entrada do Fruto Belo Fruto (KG)", "fruto_belofruto"),
            ("Entrada do Fruto Amapá (KG)", "fruto_amapa"),
            ("Entrada do Fruto Tapajós (KG)", "fruto_tapajos"),
            ("Entrada do Fruto Orgânico (KG)", "fruto_organico"),
            ("Porcentagem do Fruto Orgânico", "porcentagem_fruto_organico"),
            ("Entrada do Fruto Convencional (KG)", "fruto_convencional"),
            ("Porcentagem do Fruto Convencional", "porcentagem_fruto_convencional"),
        ],
        calc_type='sum',
        data=data
    )

    # Caminhões
    caminhoes = Caminhao.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Caminhões",
        caminhoes,
        labels_fields=[
            ("Nº Placa", "placa"),
            ("Hora Saída do Fornecedor", "hora_saida_fornecedor"),
            ("Hora Chegada na Indústria", "hora_chegada_empresa"),
            ("Tempo em Trânsito", "calcula_horario"),
        ],
        data=data
    )

    # Dados de Processamento
    dadosprocessamento = Produto.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Dados de Processamento",
        dadosprocessamento,
        labels_fields=[
            ("Fruto Total Processado (KG)", "total_frutoprocessado"),
            ("Fruto Total Polpa (KG)", "total_frutopolpa"),
            ("Fruto Mix (KG)", "total_frutomix"),
        ],
        calc_type='sum',
        data=data
    )

    # Qualidade da Matéria Prima
    qualidade = Qualidade.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Qualidade da Matéria Prima",
        qualidade,
        labels_fields=[
            ("Produto", "produto"),
            ("pH", "ph"),
            ("Acidez", "acidez"),
            ("Sólidos", "solido"),
            ("E. coli", "ecoli"),
            ("Bolor e Leveduras", "bolor_levedura"),
            ("Staphylococcus", "staphy"),
            ("Enterobactéria", "enterobacteria"),
            ("Borra", "borra"),
            ("Brix (°Bx)", "brix"),
            ("Pasteurizado", "pasteurizado"),
        ],
        calc_type='avg',
        data=data
    )

    # Aproveitamento do Tempo
    aprovtempo = Produto.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Aproveitamento do Tempo",
        aprovtempo,
        labels_fields=[
            ("Horas efetivas de Processamento (H)", "efetiva_processamento"),
            ("Horas Perdidas de Processamento (H)", "perdidas_processamento"),
            ("Aproveitamento do Tempo Industrial (%)", "aprov_tempo_industrial"),
            ("Aproveitamento do Tempo Geral (%)", "aprov_tempo_geral"),
        ],
        data=data
    )

    # Tempo perdido por Setor
    tempoperdido = Produto.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Tempo perdido por Setor",
        tempoperdido,
        labels_fields=[
            ("Falta de Fruto", "falta_fruto"),
            ("Falta de Fruto no Recebimento", "falta_fruto_recebimento"),
            ("Falta de Fruto no Envase", "falta_fruto_envase"),
            ("Falta de Fruto na Expedição", "falta_fruto_expedicao"),
        ],
        data=data
    )

    # Produções
    producoes = Producoe.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Produções",
        producoes,
        labels_fields=[
            ("Produto", "produto"),
            ("Total do Produto", "calcular_soma"),
            ("Sólido 11%", "producoe11"),
            ("Sólido 12%", "producoe12"),
            ("Sólido 13%", "producoe13"),
            ("Sólido 14%", "producoe14"),
        ],
        calc_type='sum',
        data=data
    )

    # Comercializações
    faturamento = Faturamento.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Comercializações",
        faturamento,
        labels_fields=[
            ("Produto", "produto"),
            ("Comercialização", "valor_comercial"),
        ],
        calc_type='sum',
        data=data
    )

    # Saída SubProduto
    saida_subproduto = Produto.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Saída SubProduto",
        saida_subproduto,
        labels_fields=[
            ("Caroço Molhado (M³)", "caroco_molhado"),
        ],
        calc_type='sum',
        data=data
    )

    # Compra SubProduto
    compra_subproduto = Produto.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Compra SubProduto",
        compra_subproduto,
        labels_fields=[
            ("Caroço Seco (M³)", "caroco_seco"),
        ],
        calc_type='sum',
        data=data
    )

    # Estoque
    estoque = Estoque.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Estoque",
        estoque,
        labels_fields=[
            ("Produto", "produto"),
            ("Estoque", "valor_estoque"),
        ],
        calc_type='sum',
        data=data
    )

    # Perdas
    perdas = Produto.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Perdas",
        perdas,
        labels_fields=[
            ("Recebimento (%)", "perda_recebimento"),
            ("Despolpamento (%)", "perda_despolpamento"),
            ("Envase (%)", "perda_ensave"),
            ("Expedição (%)", "perda_expedicao"),
        ],
        data=data
    )

    # Dados de Produção
    dadosproducao = Produto.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Dados de Produção",
        dadosproducao,
        labels_fields=[
            ("Horário da Saída do Fruto (H)", "hora_saida"),
            ("Horário da Chegada do Fruto (H)", "hora_chegada"),
            ("Horário da Início da Produção (H)", "hora_inicio_producao"),
        ],
        data=data
    )

    # Rendimento
    rendimento = Rendimento.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Rendimento",
        rendimento,
        labels_fields=[
            ("Recebimento", "recebimento"),
            ("Despolpamento", "despolpamento"),
            ("Envase", "envase"),
            ("Expedição", "expedicao"),
        ], calc_type='avg', data=data)

    # Paradas e Motivos
    paradas = Paradas.objects.filter(data_relatorio__lte=data)
    add_vertical_section(
        pdf,
        "Paradas e Motivos", 
        paradas, labels_fields=[
            ("Observação", "texto"),
        ], data=data)

    # 🔹 pega conteúdo em bytes
    pdf_bytes = pdf.output(dest="S").encode("latin1")

    # 🔹 salva no banco
    relatorio = RelatorioGerado(data_relatorio=data)
    relatorio.arquivo.save(f"boletim_industrital_{data}.pdf", ContentFile(pdf_bytes))

    return HttpResponseRedirect(reverse("home"))


def deletar_relatorio(request, pk):
        relatorio = get_object_or_404(RelatorioGerado, pk=pk)

        # Apagar o arquivo físico
        if relatorio.arquivo:
            arquivo_path = os.path.join(settings.MEDIA_ROOT, relatorio.arquivo.name)
            if os.path.exists(arquivo_path):
                os.remove(arquivo_path)

        # Apagar o registro do banco
        relatorio.delete()

        return redirect('home')  # ou para onde você quiser voltar