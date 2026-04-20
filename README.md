# Capítulo 7 — Deploy

Mural de recados preparado para subir na nuvem.

## Rodar local

```bash
pip install -r requirements.txt
python app.py
```

## Deploy no Render (grátis)

1. Suba a pasta no GitHub
2. Em https://render.com → **New Web Service** → conecte o repo
3. Configurações:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
4. Em **Environment**, adicione:
   - `SECRET_KEY` = qualquer string aleatória longa
5. Deploy → em ~2 min você tem uma URL pública

## Conceitos novos

- **Variáveis de ambiente** (`os.environ`): segredos ficam fora do código
- **Gunicorn**: servidor de produção (app.run é só para desenvolvimento)
- **Procfile**: diz à plataforma como iniciar o app
- **.gitignore**: o `.db` e `.env` NÃO sobem pro Git
- **Porta dinâmica** (`PORT`): a plataforma escolhe, não você
