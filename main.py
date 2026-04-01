import pandas as pd
from bcb import sgs
import sidrapy

def coletar_indicadores_macro():
    # 1. Dados do Banco Central (SGS)
    # Códigos: 433 (IPCA), 432 (Selic), 10813 (Dólar PTAX), 13982 (Reservas)
    codigos_sgs = {
        'IPCA_Mensal': 433,
        'Selic_Meta': 432,
        'Cambio_USD': 10813,
        'Reservas_Internacionais': 13982
    }
    
    # Coleta as séries do SGS (exemplo: últimos 12 meses)
    dados_bcb = sgs.get(codigos_sgs, last=12)
    
    # 2. Dados de Inadimplência no Amapá (SGS)
    # O BCB possui séries específicas por estado, como 26250 (PJ Pequeno Porte - AP)
    inadimplencia_ap = sgs.get({'Inadimplencia_AP_PJ': 26250}, last=12)
    
    # 3. Dados do IBGE (SIDRA)
    # Busca o IPCA mais recente (Tabela 7060) para conferência detalhada
    ipca_sidra = sidrapy.get_table(
        table_code='7060', 
        territorial_level="1", 
        ibge_territorial_code="all", 
        variable='63', # Variação mensal
        period='last 12'
    )
    
    return dados_bcb, inadimplencia_ap, ipca_sidra

# Exemplo de execução
dados_macro, inad_ap, ipca_detalhado = coletar_indicadores_macro()
print(dados_macro.tail())