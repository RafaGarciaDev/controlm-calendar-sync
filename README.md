# 📅 Control-M Calendar Sync

Automatiza a criação e atualização de calendários no Control-M, sincronizando com feriados, fins de semana e janelas de manutenção.

## 🛠️ Stack
`Python 3.11` `Shell Script` `Control-M API` `Supabase` `Docker` `Linux`

## ⚙️ Como Rodar
```bash
git clone https://github.com/RafaGarciaDev/controlm-calendar-sync.git
cd controlm-calendar-sync
docker-compose up -d
python src/calendar_sync.py
```

## 🧪 Testes
```bash
pytest tests/ -v
```

## 📌 Funcionalidades
- ✅ Geração de calendários mensais por job
- ✅ Exclusão automática de feriados configuráveis
- ✅ Opção de pular fins de semana por job
- ✅ Sincronização com banco de dados
- ✅ Dados simulados para demonstração
