import json

import requests
from bs4 import BeautifulSoup

url = 'https://lnfoficial.com.br/tabela-de-jogos/'

page = requests.get(url)
page.encoding = page.apparent_encoding  # corrige acentos (Ã¡ -> á)

soup = BeautifulSoup(page.text, 'html.parser')
table = soup.find('table')

jogos = []
fase_atual = None
rodada_atual = None

for row in table.find('tbody').find_all('tr'):
    if 'matches_table_stage' in row.get('class', []):
        fase_atual = row.get_text(strip=True)
        continue

    if 'matches_table_round' in row.get('class', []):
        rodada_atual = row.get_text(strip=True)
        continue

    if 'more_info' in row.get('class', []):
        continue

    data = row.find('span', class_='match-date')
    if not data:
        continue

    jogos.append({
        'fase': fase_atual,
        'rodada': rodada_atual,
        'data': data.get_text(strip=True),
        'dia_semana': row.find('span', class_='match-weekdate').get_text(strip=True),
        'hora': row.find('td', class_='match-hour').get_text(strip=True),
        'time_casa': row.find('td', class_='match-team home').find('span', class_='team-shortname').get_text(strip=True),
        'time_fora': row.find('td', class_='match-team away').find('span', class_='team-shortname').get_text(strip=True),
        'placar_casa': row.find('span', class_='home').get_text(strip=True) if row.find('span', class_='home') else None,
        'placar_fora': row.find('span', class_='away').get_text(strip=True) if row.find('span', class_='away') else None,
        'ginasio': row.find('td', class_='match-gym').get_text(strip=True),
        'cidade': row.find('td', class_='match-city').get_text(strip=True),
        'uf': row.find('td', class_='match-state').get_text(strip=True),
    })

with open('jogos.json', 'w', encoding='utf-8') as f:
    json.dump(jogos, f, ensure_ascii=False, indent=2)

print(f'{len(jogos)} jogos salvos em jogos.json')
