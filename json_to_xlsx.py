import json

from openpyxl import Workbook

with open('jogos.json', 'r', encoding='utf-8') as f:
    jogos = json.load(f)

wb = Workbook()
sheet = wb.active
sheet.title = 'Jogos'

colunas = list(jogos[0].keys())
sheet.append(colunas)

for jogo in jogos:
    sheet.append([jogo[coluna] for coluna in colunas])

wb.save('jogos.xlsx')
print(f'{len(jogos)} jogos salvos em jogos.xlsx')
